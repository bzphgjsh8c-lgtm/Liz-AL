"""Offline integration tests with local text, synthetic noise and random weights."""
import torch
from accelerate import Accelerator
from diffusers import DDIMScheduler
from transformers import BertConfig, BertModel
from tokenizers import Tokenizer, models, pre_tokenizers


def test_token_encoder_on_cpu():
    """Run a small encoder step including gradients, without pretrained files."""
    torch.manual_seed(19)
    engine = Accelerator(cpu=True)
    tokenizer = Tokenizer(models.WordLevel(
        {"[UNK]": 0, "Chuyến": 1, "tàu": 2, "cuối": 3, "막차": 4}, unk_token="[UNK]"))
    tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()
    ids = tokenizer.encode("Chuyến tàu cuối 막차").ids
    assert ids == [1, 2, 3, 4]
    config = BertConfig(vocab_size=5, hidden_size=16, intermediate_size=32,
                        num_hidden_layers=1, num_attention_heads=2, max_position_embeddings=8)
    model = engine.prepare(BertModel(config, add_pooling_layer=False))
    result = model(input_ids=torch.tensor([ids])).last_hidden_state
    assert result.shape == (1, 4, 16) and result.device.type == "cpu"
    engine.backward(result[0, 0, 0])
    grad = model.get_input_embeddings().weight.grad
    assert torch.isfinite(grad).all() and grad.abs().sum() > 0
    print("CPU encoder + backward:", sum(p.numel() for p in model.parameters()), "parameters")


def test_diffusion_roundtrip():
    """Use a known noise tensor to check DDIM's inverse, not image quality."""
    schedule = DDIMScheduler(num_train_timesteps=100)
    schedule.set_timesteps(10)
    image = torch.linspace(-.8, .8, 64 * 64).reshape(1, 1, 64, 64)
    noise = torch.randn(image.shape, generator=torch.Generator().manual_seed(19))
    t = schedule.timesteps[4]
    noisy = schedule.add_noise(image, noise, t[None])
    assert not torch.allclose(noisy, image)
    predicted = schedule.step(noise, t, noisy).pred_original_sample
    torch.testing.assert_close(predicted, image, atol=1e-6, rtol=0)
