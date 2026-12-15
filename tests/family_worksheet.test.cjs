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

test('ambassador message counts whitespace-separated words and enforces 30–50 bounds', () => {
 const {wordCount, validLength} = require('../static/js/family_worksheet.js');
 const field = {min_words:30,max_words:50};
 const message = n => Array(n).fill('em').join(' ');
 assert.equal(wordCount('   '),0);
 assert.equal(wordCount('Em  tự hào\ntruyền thống'),5);
 assert.equal(validLength(field,message(29)),false);
 assert.equal(validLength(field,message(30)),true);
 assert.equal(validLength(field,message(50)),true);
 assert.equal(validLength(field,message(51)),false);
 assert.equal(validLength({},'câu tự luận bình thường'),true);
});

test('grade 9 message uses independent 20–30 word bounds', () => {
 const {validLength} = require('../static/js/family_worksheet.js');
 const field = {min_words:20,max_words:30};
 const message = n => Array(n).fill('em').join(' ');
 assert.equal(validLength(field,message(19)),false);
 assert.equal(validLength(field,message(20)),true);
 assert.equal(validLength(field,message(30)),true);
 assert.equal(validLength(field,message(31)),false);
 assert.equal(validLength(field,''),false);
});
