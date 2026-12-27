import {readFileSync,readdirSync} from 'node:fs';
import {records,chapter} from './data.mjs';
const read=name=>readFileSync('content/'+name,'utf8');
const options=Object.fromEntries(read('settings.txt').trim().split(/\r?\n/).filter(line=>line.includes('=')).map(line=>{
  const at=line.indexOf('=');
  return [line.slice(0,at).trim(),line.slice(at+1).trim()];
}));
export const book={site:options['Site name']||'Fieldnotes',collection:options.Collection,heading:options.Headline,intro:options.Introduction,directory:options.Directory||'People',entry:options.Entry||'Profile',date:options['Date label']||'Date',source:options['Source label']||'Source'};
export const people=records(read('people.csv')).map(p=>({...p,url:'/people/'+p.slug+'/'}));
export const chapters=readdirSync('content/handbook').filter(f=>f.endsWith('.md')).sort().map(f=>{
  const c=chapter(f,read('handbook/'+f));
  return {...c,url:'/handbook/'+c.slug+'/'};
});
export const catalog=[
  ...chapters.map(c=>({title:c.title,url:c.url,topic:'Handbook',excerpt:c.plain.trim().split('\n')[0],text:c.plain})),
  ...people.map(p=>({title:p.name,url:p.url,topic:p.topic,excerpt:p.summary,text:[p.date,p.body,p.source].join(' ')}))
];
