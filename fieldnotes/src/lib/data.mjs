import { parse } from 'csv-parse/sync';
import { marked } from 'marked';
import clean from 'sanitize-html';

export function records(text) {
  const cols = 'slug,name,date,topic,source,summary,body';
  let rows;
  try {
    rows = parse(text, {bom:true, skip_empty_lines:true, trim:true});
  } catch (e) {
    throw Error('people.csv near line '+e.lines+': Check the column count and quotes. Save as comma-separated CSV UTF-8. '+e.code);
  }
  if (rows.shift()?.join(',') !== cols) throw Error('people.csv needs this first row: '+cols);
  const seen = new Set();
  return rows.map((row,i) => {
    const item = Object.fromEntries(cols.split(',').map((key,n) => [key,row[n].trim()]));
    const where = 'people.csv entry '+(i+1)+': ';
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(item.slug)) throw Error(where+'Use a short address like mary-smith in the slug column.');
    if (seen.has(item.slug)) throw Error(where+'Two entries use '+item.slug+'. Give each one a different slug.');
    if (!item.name) throw Error(where+'Fill in the name column.');
    seen.add(item.slug);
    return item;
  });
}

export function chapter(filename, text) {
  const slug=filename.slice(0,-3);
  if(!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug)) throw Error('Use lowercase letters, numbers and hyphens in handbook filenames: '+filename);
  const [first,...rest]=text.trim().split(/\r?\n/);
  if(!/^#\s+\S/.test(first)) throw Error(filename+' must start with # followed by a space and your title.');
  const html=clean(marked.parse(rest.join('\n')), {allowedTags:['p','strong','em','a','ul','ol','li','blockquote','h2','h3','h4','hr','code','pre','br','table','tr','td','thead','tbody','th'],allowedAttributes:{a:['href','title']}});
  return {slug,title:first.slice(1).trim(),html,plain:clean(html,{allowedTags:[],allowedAttributes:{}})};
}
