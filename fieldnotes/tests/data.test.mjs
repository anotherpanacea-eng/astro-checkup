import test from 'node:test';
import assert from 'node:assert/strict';
import {records,chapter} from '../src/lib/data.mjs';
import {catalog,people,chapters} from '../src/lib/book.mjs';
const header='slug,name,date,topic,source,summary,body\n';
const row='one,"One, Test",1990,History,Source,Example,"First line\nSecond line"';
test('reads an exported spreadsheet',()=>{
 const [r]=records('\uFEFF'+header+row);
 assert.equal(r.name,'One, Test');
 assert.equal(r.body,'First line\nSecond line');
});
test('catches duplicate addresses',()=>assert.throws(()=>records(header+row+'\n'+row),/different slug/));
test('rejects a path in a slug',()=>assert.throws(()=>records(header+row.replace('one','../bad')),/address/));
test('rejects a missing column',()=>assert.throws(()=>records(header+'a,b,c'),/column/));
test('removes scripts in Markdown',()=>assert.equal(chapter('intro.md','# Welcome\n\n<script>alert(1)</script>').html.includes('script'),false));
test('explains a missing heading',()=>assert.throws(()=>chapter('start.md','Title'),/title/));
test('all entries are searchable',()=>assert.equal(catalog.length,people.length+chapters.length));
