export const HADIS=`Ameller niyetlere göredir.|Buhârî, Bed’ü’l-Vahy, 1|Niyet
Müslüman, elinden ve dilinden Müslümanların güvende olduğu kimsedir.|Buhârî, Îmân, 4|Ahlak
Hiçbiriniz, kendisi için istediğini kardeşi için de istemedikçe gerçekten iman etmiş olmaz.|Buhârî, Îmân, 7|Kardeşlik
Kolaylaştırın, zorlaştırmayın. Müjdeleyin, nefret ettirmeyin.|Buhârî, İlim, 11|Kolaylık
Sizin en hayırlınız, Kur’an’ı öğrenen ve öğretendir.|Buhârî, Fezâilü’l-Kur’ân, 21|Kur’an
Merhamet etmeyene merhamet edilmez.|Buhârî, Edeb, 18|Merhamet
Allah’a ve ahiret gününe inanan, ya hayır söylesin ya da sussun.|Buhârî, Edeb, 31|Güzel Söz
Güçlü kimse güreşte yenen değil, öfkelendiğinde kendine hâkim olandır.|Buhârî, Edeb, 76|Sabır
Temizlik imanın yarısıdır.|Müslim, Tahâret, 1|Temizlik
Din samimiyettir.|Müslim, Îmân, 95|Samimiyet
Güzel söz sadakadır.|Buhârî, Edeb, 34|Güzel Söz
Allah’ın en sevdiği amel, az da olsa devamlı yapılandır.|Buhârî, Rikâk, 18|İbadet
Bizi aldatan bizden değildir.|Müslim, Îmân, 164|Dürüstlük
Allah sizin görünüşünüze ve mallarınıza değil, kalplerinize ve amellerinize bakar.|Müslim, Birr, 34|Samimiyet
Hayâ imandandır.|Buhârî, Îmân, 16|Ahlak
Kardeşine gülümsemen sadakadır.|Tirmizî, Birr, 36|Kardeşlik
Allah’ın en sevdiği amel, vaktinde kılınan namazdır.|Buhârî, Mevâkîtü’s-Salât, 5|Namaz
Veren el, alan elden üstündür.|Buhârî, Zekât, 18|Cömertlik`.split('\n').map(s=>s.split('|'));
export const TECVIT={'Uzatma':[
['Medd-i Tabiî','Uzatma harfinden (elif, vav, ya) sonra hemze ya da sükûn yoksa 1 elif uzatılır.','ا و ي','قَالَ'],
['Medd-i Muttasıl','Uzatma harfinden sonra hemze aynı kelimede gelirse 4 elif uzatılır.','ء','جَٓاءَ'],
['Medd-i Munfasıl','Uzatma harfinden sonra hemze ayrı kelimede gelirse uzatılır. Uygulamada 4 elif tercih edilir.','ء','يَٓا اَيُّهَا'],
['Medd-i Lâzım','Uzatma harfinden sonra kalıcı sükûn ya da şedde gelirse 4 elif uzatılır.','','وَلَا الضَّٓالّ۪ينَ'],
['Medd-i Ârız','Uzatma harfinden sonra yalnızca durunca oluşan sükûn gelirse 1 ile 4 elif arasında uzatılır.','','نَسْتَع۪ينُ'],
['Medd-i Lîn','Üstünden sonra gelen sâkin vav ya da ya’nın ardında sükûn varsa uzatılır.','و ي','قُرَيْشٍ']],
'Nun ve Tenvin':[
['İzhar','Sâkin nun ya da tenvinden sonra boğaz harfi gelirse nun açıkça okunur.','ا ه ع ح غ خ','مَنْ اٰمَنَ'],
['İhfâ','Sâkin nun ya da tenvinden sonra bu 15 harften biri gelirse nun, genizden gizlenerek okunur.','ت ث ج د ذ ز س ش ص ض ط ظ ف ق ك','مِنْ قَبْلِ'],
['İklâb','Sâkin nun ya da tenvinden sonra be gelirse nun, mim’e çevrilip genizden okunur.','ب','مِنْ بَعْدِ'],
['İdgam-ı Mea’l-Gunne','Sâkin nun ya da tenvin, bu harflerden birine genizden okunarak katılır.','ي م ن و','مَنْ يَقُولُ'],
['İdgam-ı Bilâ Gunne','Sâkin nun ya da tenvin, lâm ve râ’ya genizden okunmadan katılır.','ل ر','مِنْ رَبِّهِمْ']],
'Katma':[
['İdgam-ı Misleyn','Aynı harfin sâkini, hemen ardından gelen harekelisine katılır.','','كَمْ مِنْ'],
['İdgam-ı Mütecâniseyn','Çıkış yeri aynı olan harflerden sâkini, sonrakine katılır.','ط د ت  •  ظ ذ ث  •  ب م','قَدْ تَبَيَّنَ'],
['İdgam-ı Mütekāribeyn','Çıkış yeri ya da özelliği yakın olan harflerden sâkini, sonrakine katılır.','ل ر  •  ق ك','قُلْ رَبِّ'],
['İdgam-ı Şemsiyye','Bu harflerden önce gelen “el” takısının lâm’ı okunmaz, sonraki harfe katılır.','ت ث د ذ ر ز س ش ص ض ط ظ ل ن','اَلشَّمْسُ'],
['İzhâr-ı Kameriyye','Bu harflerden önce gelen “el” takısının lâm’ı açıkça okunur.','ا ب ج ح خ ع غ ف ق ك م و ه ي','اَلْقَمَرُ']],
'Diğer':[
['Kalkale','Bu harfler sâkin olunca sesi kuvvetlice yankılanarak okunur.','ق ط ب ج د','اَحَدٌ'],
['Hükmü’r-Râ','Râ genellikle üstün ve ötrede kalın, esrede ince okunur.','ر','رَبِّ  •  رِجَالٌ'],
['Lafzatullah','“Allah” lafzının lâm’ı üstün ve ötreden sonra kalın, esreden sonra ince okunur.','','هُوَ اللّٰهُ  •  بِسْمِ اللّٰهِ'],
['Sekte','Nefes almadan sesi kısa süre kesmektir. Âsım kıraatinin Hafs rivayetinde dört yerdedir: Kehf 1, Yâsîn 52, Kıyâme 27, Mutaffifîn 14.','','مَنْ ۜ رَاقٍ']]};

export const DINI=[['2027-01-04','Miraç Kandili'],['2027-01-22','Berat Kandili'],['2027-02-08','Ramazan Başlangıcı'],['2027-03-05','Kadir Gecesi'],['2027-03-08','Ramazan Bayramı Arifesi'],['2027-03-09','Ramazan Bayramı'],['2027-05-15','Kurban Bayramı Arifesi'],['2027-05-16','Kurban Bayramı'],['2027-06-06','Hicri Yılbaşı'],['2027-06-15','Aşure Günü'],['2027-08-13','Mevlid Kandili'],['2027-11-29','Üç Ayların Başlangıcı'],['2027-12-02','Regaib Kandili'],['2027-12-24','Miraç Kandili']];
export const RAMAZAN=['2027-02-08','2027-03-08'];
