import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import PptxGenJS from 'pptxgenjs';
import JSZip from 'jszip';

const deck = new PptxGenJS();
deck.layout = 'LAYOUT_WIDE';
deck.author = 'Liz-AL';
deck.title = 'Nút ba lá';
const pages = [
  ['MANIM', 'Một nét vẽ', 'Một điểm đi dọc đường cong khép kín. Đường đi tạo thành ba vòng và tự cắt tại ba vị trí.', 'manim','080E22','76F5E0'],
  ['THREE.JS  +  GSAP', 'Thêm chiều sâu', 'Khi nâng một nhánh lên và hạ nhánh kia xuống ở mỗi giao điểm, ta thấy cách sợi dây luồn qua chính nó.', 'webgl','08091A','EC9BFF'],
  ['BLENDER', 'Đan nhiều sợi', 'Các sợi màu xoắn quanh cùng một đường cong. Ánh sáng phản chiếu cho thấy độ cong và khoảng cách giữa các sợi.', 'blender','071324','FFA080'],
];
for (const [i,[tool,title,body,picture,bg,accent]] of pages.entries()) {
  const slide = deck.addSlide();
  slide.background = {color:bg};
  function label(text, x,y,w,h,fontSize,extra={}) {
    slide.addText(text, {fontFace:'Arial',x,y,w,h,fontSize,color:'F6F6FF',margin:0,
      align:'left',valign:'middle',lang:'vi-VN',...extra});
  }
  label('LIZ-AL     /     NÚT BA LÁ',.75,.65,7,.35,14,{charSpacing:2,bold:true});
  label('0'+(i+1)+'    /    03',10.55,.65,2,.35,14,{align:'right',color:accent});
  slide.addImage({path:'out/'+picture+'.png',x:5.6,y:1.71,w:7.65,h:4.303,altText:title});
  label(tool,.75,2.02,5,.37,13,{charSpacing:2,bold:true,color:accent});
  label(title,.72,2.52,5.1,.84,37,{bold:true});
  label(body,.75,3.68,4.67,2.3,19,{color:'D6DAF0',valign:'top',lineSpacingMultiple:1.2});
  slide.addShape(deck.ShapeType.line,{x:.75,y:6.7,w:11.8,h:0,line:{color:'454961',width:1}});
  slide.addShape(deck.ShapeType.line,{x:.75,y:6.7,w:11.8*(i+1)/3,h:0,line:{color:accent,width:2}});
}
const fileName = 'out/Liz-AL.pptx';
await deck.writeFile({fileName});
const zip = await JSZip.loadAsync(readFileSync(fileName),{checkCRC32:true});
assert.equal(zip.file(/^ppt\/slides\/slide\d+\.xml$/).length,pages.length);
for (const [i,[,title,,picture]] of pages.entries()) {
  const xml = await zip.file('ppt/slides/slide'+(i+1)+'.xml').async('string');
  assert.ok(xml.includes(title) && xml.includes('<p:pic>'));
  const images = zip.file(/^ppt\/media\/.+\.png$/);
  const bytes = readFileSync('out/'+picture+'.png');
  assert.ok((await Promise.all(images.map(f=>f.async('nodebuffer')))).some(buf=>buf.equals(bytes)));
}
console.log('PptxGenJS OK:',fileName, pages.length,'slides and embedded PNGs verified');
