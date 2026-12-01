import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';

const root=new URL('../dist/',import.meta.url);
for(const lang of ['th','en']){
 const html=readFileSync(new URL(`${lang}/home/index.html`,root),'utf8');

 test(`${lang}: original banner and BTS film sit above the concept C scenes`,()=>{
  assert.match(html,/<section\b[^>]*class="hero"/);
  assert.match(html,/<video\b[^>]*id="hero-video"[\s\S]*?video-banner\.mp4/);
  assert.match(html,/<div class="hero-brand-copy"><h1[^>]*><span><b>B<\/b>orderless<\/span><span><b>T<\/b>ransform<\/span><span><b>S<\/b>olutions<\/span><\/h1>/);
  assert.match(html,/<a\b[^>]*class="hero-scroll-cue"/);
  assert.match(html,/<section\b[^>]*class="c-investor"/);
  for(const value of ['7,492','2,822','(388)']) assert.ok(html.includes(value));
  for(const asset of ['financial-architecture-panel.png','business/move-glam.webp'])
   assert.ok(existsSync(new URL(`assets/${asset}`,root)));
 });

 test(`${lang}: city story omits the three marked elements`,()=>{
  const story=html.match(/<section\b[^>]*class="c-story"[\s\S]*?<\/section>/)?.[0];
  assert.ok(story,'Missing city story');
  assert.doesNotMatch(story,/c-chip|c-text-action|story-route/);
  assert.match(story,/<h2>\s*(?:เรา|We)/);
  assert.match(story,/c-story-visual/);
 });

 test(`${lang}: business controls and featured photo point to local pages`,()=>{
  for(const slug of ['move','mix','match']){
   const tag=[...html.matchAll(/<button\b[^>]*>/g)].map(m=>m[0]).find(t=>t.includes(`data-business="${slug}"`));
   assert.ok(tag,`Missing ${slug} control`);
   assert.ok(tag.includes(`data-href="/${lang}/our-business/${slug}/"`));
   assert.ok(existsSync(new URL(`${lang}/our-business/${slug}/index.html`,root)));
  }
  assert.match(html,new RegExp(`<a\\b[^>]*class="c-business-photo"[^>]*href="/${lang}/our-business/move/"`));
 });

 test(`${lang}: documents, sustainability and news tiles have working local links`,()=>{
  for(const route of [
   'investor-relations/home/',
   'investor-relations/document/yearly-reports/',
   'investor-relations/document/investor-presentation/',
   'investor-relations/document/shareholder-meetings/',
   'sustainability/sustainability-at-bts-group/',
   'update/news-event/',
   lang==='th'?'detail/cbf01848ae5a/':'detail/1c401fa778a8/',
   lang==='th'?'detail/6d3848547c94/':'detail/5b8a603c7df8/',
   lang==='th'?'library/204615-ae4fd4/':'library/204616-5f17cd/',
  ]){
   assert.ok(html.includes(`href="/${lang}/${route}"`),`Missing link to ${route}`);
   assert.ok(existsSync(new URL(`${lang}/${route}index.html`,root)),`Missing page for ${route}`);
  }
 });
}
