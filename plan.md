# Convert Chinese text in GB18030 to UTF-8 and break it into chapters

ghost_candle.txt is a Chinese text with multiple chapters. 
Chapters are indicated as such: 正文第一章白纸人 where 正文第一章 means first chapter, and 白纸人 means title of the chapter. The second chapter is 正文第二章鼠友， where 正文第二章 means second chapter, and 鼠友 means title of the chapter   and so on. The intro is 正文引子.

1. take ghost_candle.txt, detect the language and convert it into UTF-8
2. Break it up into chapters in html, following the format in fomat.html. Each html file should have 1 chapter. Start with the introduction. 
3. Make sure each line is wrapped around <p> tags
4. Create an index page that will link to each chapter
5. Start with the introduction
6. Store the files in a directory called ghost_candle