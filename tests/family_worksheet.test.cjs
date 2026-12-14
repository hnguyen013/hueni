const {test} = require('node:test');
const assert = require('node:assert/strict');
const {normalize, isCorrect} = require('../static/js/family_worksheet.js');
test('multi-answer requires all correct options and no extra options', () => {
 const field = {correct:[0,1,2]};
 assert.equal(isCorrect(field,['2','0','1']),true);
 for (const values of [[],['0'],['0','1','2','3'],['0','1','3']]) assert.equal(isCorrect(field,values),false);
});
test('Vietnamese text accepts case, whitespace, Unicode normalization and listed synonyms', () => {
 const field = {answers:['hiếu học','chăm học']};
 assert.equal(isCorrect(field,['  HIẾU   HỌC. ']),true);
 assert.equal(isCorrect(field,['hiếu học'.normalize('NFD')]),true);
 assert.equal(isCorrect(field,['chăm học']),true);
 assert.equal(isCorrect(field,['không hiếu học']),false);
 assert.equal(isCorrect(field,[]),false);
});
test('selection zero is a valid answer; empty or wrong selections are rejected', () => {
 assert.equal(isCorrect({correct:[0]},['0']),true);
 assert.equal(isCorrect({correct:[0]},[]),false);
 assert.equal(isCorrect({correct:[0]},['1']),false);
});
