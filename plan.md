# Convert Chinese text in GB18030 to UTF-8 and break it into chapters

seven_relics.txt is a Chinese text with multiple volumes and chapters. Each volume has multiple chapters. 
Volumes are indicated as such: 第一卷：渔线人偶 where 第一卷 means first volume.

1. take seven_relics.txt, detect the language and convert it into UTF-8
2. Break it up into volumes in html, following the format in fomat.html. Each html file should have 1 volume. 
3. Make sure each line is wrapped around <p> tags
4. Create an index page that will link to each volume