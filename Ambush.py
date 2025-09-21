# รายชื่อสมาชิก
# 1. นาย ปภังกร อุ่นสิริชัย 1-65-07-0713-4
# 2. นาย สุวิจักขณ์ ตั้งชูทวีทรัพย์ 1-65-07-0804-1

import random
while True:

#___________Player Stat___________

        health = 100 #(Customizable)
        max_health = health
        mana = 60 #(Customizable)
        max_mana = mana
        item_cnt = 5 #(Customizable)
        item_max = item_cnt
        mana_cost = 5 #(Customizable)
        phy_cost = 3 #(Customizable)
        turn = "1"
        item_bot = 3 #(Customizable)
        onemore = 1

#___________Enemy Type___________

        enemy_type = random.randint(0,16)
        weakness = []
        resist = []
        absorb = []
        enemy_class = "weak"
        if enemy_type == 1:
                enemy_name = "Slime"
                health_bot = random.randint(45,55)
                weakness = ["fire","wind"]
                resist = ["phy"]
                enemy_art = "MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMMMMWNXKKNWMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMMNOdlc:ccokXWMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMNXOl;,,,,,,,,:dXMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMNxc::::;''',,''.;0MMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMWk;,;;,,,'..','...oWMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMWk:;:;',:,...;,.   cNMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMNx:;::,',,..'',..   '0MMMMMMMM\nMMMMMMMMMMMMMMMMMMWKl,;:,..'',,,,,....   lNMMMMMMM\nMMMMMMMMMMMMMMMMMNx:',:,...''..   ...    .OMMMMMMM\nMMMMMMMMMMMMMMMMXd;;;;,,,,'.       ...    lNMMMMMM\nMMMMMMMMMMMMMWKx:,,''',,........'''....   .oWMMMMM\nMMMMMMMMMMWKxl:,,','..'''''..... ..''..    .xWMMMM\nMMMMMMMMWOc'.'''',;...,,,,..  ..     ..     ,KMMMM\nMMMMMMWKo'.','..,,'';:;;'..   .,.           .xWMMM\nMMWN0kl,...,'.',..,cc;,.........        .    ,dKWM\nMMWKkdolc;;;:ll;;:oxdoodkkO00kdlclddoccoxxxxxxx0WM"
        elif enemy_type == 2:
                enemy_name = "Jack-o'-lantern"
                health_bot = random.randint(50,60)
                weakness = ["ice","wind"]
                absorb = ["fire"]
                enemy_art = "MMMMMMMMMMMMMMMMMMMMMMWXkdl:;;,',:c;,':0MMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMWXkxkO0X0o;'..''.'xMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMWMMMMMMMNx,.''...oWMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMMMMW0c,,'....cNMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMMMWKxlc:;'...:XMMMMMMMMM\nMMMMMMMMMMMMMMMMWXOO00KKKK00OkkkkOkxol;lXMMMMMMMMM\nMMMMMMMMMMMMMMMMMNOdl:;,;;;,,;;;:cccloldXMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMWXk:'''''''........;kNMMMMMMMM\nMMMMMMMNKkKWMMMMMMMMMXkc:c:,''..;,.......;lkXWMMMM\nMMMMMNx;. ,OWMMMMWWMWOlcdklco:',;,....'.'c:;:oxKWM\nMMMW0;.    .:llcccclol;col:lo,;:,'''..,.;KWNXK0KWM\nMMWk'          ........,::;cc'..';;,',,.lXMMMMMMMM\nMMO'         . . .:l'.....';;;,....'...cKMMMMMMMMM\nMWo.           . .,,.........'',,..',ckNMMMMMMMMMM\nMWl            .... ..,'............:xKK00NMMMMMMM\nMMd.              . .;o:...........:oollc:kWMMMMMM\nMMk.                .....  ..... .'::;;;:c0MMMMMMM\nMM0' .          ..  ..........   .'cccoxk0NMMMMMMM\nMMXl. ..  ............... ..    .,dkl;dNMMMMMMMMMM\nMMMNx,.         . ...         ..lOOkxk0WMMMMMMMMMM\nMMMMMNOo;'.                 ..,;cok0NMMMMMMMMMMMMM\nMMMMMMMMWXOo,.        .:;..  'lc',OWMMMMMMMMMMMMMM\nMMMMMMMMMMMNo.     .;o0W0d, .dXKk0WMMMMMMMMMMMMMMM\nMMMMMMMMMMMNo. ..:oONMMMN0oc0WMMMMMMMMMMMMMMMMMMMM"
        elif enemy_type == 3:
                enemy_name = "Pixie"
                health_bot = random.randint(40,50)
                weakness = ["ice","phy"]
                resist = ["elec"]
                enemy_art = "                                   ,c,....     .',;'.. \n                                 .dO;      .,lx0Ol;....\n                                ,OWO.   .;d0NWWx.    ..\n                               ,0NW0, .cONWWWWO.\n                               .ckXXXKl:ONNNWWWX;\n                               .lKKKKK00KNNNNNWXc\n                                ,k0000O00KXXNNNK:\n                                 cOOOOOO000KXNN0c..\n                        ',...  .oOOOOOO0000K0d:,'...\n                     ;o:,;,'..oOOOOO0000KXl  ..  ..\n                   'l:':xdl;'lOOOOOO00KKx.      ..  \n                 ...;kKKx,'dKK0Oxolll;.        \n                        ';ll,,lOXNNx.              \n                          .:clllo0K:            \n                             ,cc;,':o;    .     \n                                .,;;,',;.        \n                                  .;;,'.,;.        \n                                .,::c;'.';.        \n                       .....',:ldk0Okc. .;.       \n                      ';;,;;;',xKKK0x;.  .,'      \n                    ';;'......;dxoc:...   .,;'.   \n                   ,c;'..     ...           ..   \n                  .;:,....               \n                         .,;'.   .'..             \n                      .';,..      .''.             \n                    ';;'          .,,.            \n                  .''.             .;;.           \n                  ..                .,.          \n                                      ..           "                  
        elif enemy_type == 4:
                enemy_name = "Agathion"
                health_bot = random.randint(45,60)
                weakness = ["wind"]
                resist = ["elec","phy"]
                enemy_art = "                    '.       \n                                        .;.                            \n                   .;'.,::coooolc:;'.  ..         \n                    ':llllox0Okdddxxdc;';'        \n                    .,:clloOKKOoloododklc:.       \n                    .';odddxkkxdoddodkX0l'        \n                 ....';:cllodxxdddolodxxl.        \n                .....;lllllc::cllooooddxl.        \n   .';:c:;.   .........',;;;,,,'',,;;;;;'.;;'     \n  .,cc;'.''..';.............',,,,,,,,,'',,,;'.    \n  ';:'      .'........',,;;;;;,,,,,,,,,,,;;'',,,. \n  .,,.      .........',,;::cllllllccc:;;;:l:...,;.\n   .'.      .........',;::clllolllccc:::;:l'  ..'.\n    ...     ..  ....'',;:cccllllcllc::c:,:l'....  \n     ...    ..  ....',;;:ccc::cc::ccc:;,,cc'...   \n       ...   .  ....',;:clc::ccc::lllc,,:c;..     \n         ...  ......',;:clc;;:;,,;::;,.,c,        \n           ... .....',;:cccc,';:,'',,,,:'         \n         .....  ......',,;:::,,,,..,,,,'          \n         ....  .............'''.......            \n                .....''.';;;::;;;:;...            \n                ....',,,:lllllllll;.              \n                 ....,;:ccccccccc,.               \n                    ....''',,''..                 \n"
        elif enemy_type == 5:
                enemy_name = "Mandrake"
                health_bot = random.randint(35,70)
                weakness = ["fire"]
                resist = ["elec"]
                enemy_art = "                       ....   ,' ..\n                      ,c,  ....,,.              \n               ....   ..'';:;,,::,,,.  ..         \n             .coddl;'..',,;::,,,..';:cclol;.      \n           .;oddoc,.   .....'.....  .'clloo;.     \n          .;cll:.      ...........    .';:::'     \n          ';:;.         .........       .',;,.    \n         .',.        ....''''......       .',.    \n         ...          ,::cclccc:;;.        .'.    \n                     .lOOO00000OOx'               \n                    .:kNXXKXNNXKXKo.              \n                    .dXXOxONWN0k0Xk'              \n                     .;xK0XWNNXKOl.               \n                       .o0KNKXXk,                 \n                        ..,oddc.                  \n                   ,lollloolccc:ccll;.            \n                 .,:::dO0KX0k0KOOd;,,'.           \n                    .;dxkkkkkOkxdol'              \n                   .ckkxkkkO00kdloxOc.            \n                  .o0XXKKKKXXXKx:cOXXd'           \n               .,o0X0KNWWWWNXKd.  ;kXX0l.         \n            .;dOXXOloKWNWWNXKx'    .lOXXOd:'.     \n        .,:ok0Oxc,. :XNNNNXX0:       .;ldxkkdl;.  \n      .;::;,'..     ;KNNNNXX0;           ....';;. \n     ..             .xXNNNNNXx'                 ..\n                     :KNWWWNNXO,                  \n                    ;ONWWWWWNXXd.                 \n                  'xXWWWWWNNXKKl                  \n                .oXWWWWNNXXXK0x'                  \n              .cKWWWNNXXKK00kxd'                  \n             :ONWNNXXKK0Okkxxxx:                  \n           'xXNNXXKK0kl;cxxxxxkd.                 \n          cKWNXKK0ko,.  .:oxxxkk;                 \n        .lXNXK0xl;.       'dxxkOl.                "
        elif enemy_type == 6:
                enemy_name = "Cait Sith [Boss]"
                health_bot = random.randint(110,140)
                weakness = ["wind"]
                resist = ["elec"]
                enemy_class = "boss"
                enemy_art = "0KK0d,...''';xKKKKKK00K00000KKKKKKKKKKKKK00000OOkk\n0KKO:..,lxkxk0KKKKKKKKKKKK000000KKKKKKKKKK0Okxxxxd\nKK0o...l0KKKKKKKKKKKKK0xolc:::::cldkO00Okdllllooll\nKK0l..'dKKKKKKKKKKK0ko:'...........';oddc;'',;cllo\nKK0o...lOKKKKKKKK0xl;.................:ll;.....;ll\n0KKOc...l0KK0000xc''.....,::.....,c;..;loll:,...:l\nKKKKO:...ck00Od:'.....................cooool:...:o\nKKKKKOc...,oo:'.....................':oddoc;....:o\nK00000k:..........................';clccc;'....;lo\nOkkxxddl;........................,cc;,'......,ldoo\ndooooooo:.................................,:loodoo\noolllllo;..............................,:codddoooo\nollllloc'...........................,:lodooddddodd\nllllool,..........................':looododxdddddd\nllolll:.............'','.........'coooddddddddxddd\nllooll;......,::;:cllodo;'.......:odddxxdddxxxddxd\nooooo:'....':ooodoodddddl:'.....'cxxdddxxddxxxxxxd\nooool;.....:ooooooodddddol;......cdddddddodxdddxxd\nloool;....'lddoododxdoddddc......cddoddddddddddxxx\nllodc'....:oddoodddddoodxxd;....'cdddxddddddddddxx\nllll,....;ooodddddoooodddddo;...'cddddddddxxxxdddd\ndooc....'coooddxddodddddddddc'..'cdodddddxxdxxdddd\ndddl,...,ldollooodoodddoddddo:...,cloddddddddddddd\ndddo:,',;:cccllllooooooooooool,.....;odddxdddddxdd\nxxxdllc::::clllllllcclllodlcod:'.,,':oddxxdooxxxdo"
        elif enemy_type == 7:
                enemy_name = "Bicorn"
                health_bot = random.randint(70,95)
                weakness = ["elec"]
                enemy_class = "normal"
                enemy_art = "                      ':cclo:.\n                   .''.....:l,    ..             \n                    .       .co'  ...'.           \n                             'l:.    .,.          \n                             .:;.   .,'           \n                      .      .'.    ..            \n                   .cdkxl:,.;c,;l'..              \n                 .;dOOkO0KOxo:ckOl,..             \n                .;ldlc:cllllc:;:d:.               \n               ..:c:::;;,'';::::oc                \n             .odc;;:::;;,'...'cclc.               \n      .:'    .ll;;:::;'..    .';:,.               \n .,;:lkK0;  .,:::c;,,,''...   .'.                 \n,O0d:'.'xOc'';;:;,,:ccc::;;.                      \nkd.     :KXkc,,;;:clllc:;,,.                      \nd,      cNNKk:,:;',,;;,',,'...   ......     ..,,. \n       ;Ox,'clc:,''''..'''''......',;;;,.      lk,\n     .lXx.   .,;'..'..',,,,,'.......''.....    cXx\n      cKo          .,,,,''''....  ......','.':d0Xx\n      .xO'          .......     ..',,,'.'':k0KK0x;\n       ..                     ..,;,'.....;xOkkd:. \n                              .,,....  .,;,,'..   \n                             .',,....             \n                             .......,:;,.         \n                                    ;0XO;         \n                                  .:odl.          \n                               .oOOl.             \n                            .,cdkc.               \n                           .oOl.                  \n                            '.                    "
        elif enemy_type == 8:
                enemy_name = "Berith"
                health_bot = random.randint(120,160)
                weakness = ["ice"]
                resist = ["phy"]
                absorb = ["fire"]
                enemy_class = "normal"
                enemy_art = "WWWWWWWWWWWWWWWW0odKNWWWWWWWWWWWWWWWWWWWWWWWWWWWWW\nWWWWWWWWWWWWWWWNo..,:clxXWWWWWWWWWWXOKWWWWWWWWWWWW\nWWWWWWWWWWWWXOkd;... ...oXNW0oxKWWW0:;xKWWWWWWWWWW\nWWWWWWWWWWWWNx,.....  ..;oOKc..oWMKc'..,oKWWWWWWWW\nWWWWWWWWWWWNk:'......  ...',;dc:OXo''..  lWWWWWWWW\nWWWWWWWWWWWO;',,......      .:ld0Nk'.... 'xOkkk0NW\nWWWWWWWWWWO;.''.. ...'..       cNMNl....  .... .kW\nWWWWWWWWWk,....,,..'''..     .:ONXx;... ...... ;KW\nWWWWWWWWWKd:,:c:,''''..     .lOKk:'............:xK\nWWWWWWWWWWN0o;....''..      .,:;.................c\nWWWWWWWWNKd;..........         .,::,....     ....'\nWWXk0WWKd:,,,,,,,,,,'..    ':,.l0XNKl'...    ,kkok\n0d:..:lc,,,,,,,,,'''... ...','':loxkx;...... ;KMWW\nx,.,'...',,,,,,''......   ..............'....,OMWW\nl.'dOc'..',,,''.............  .''.   .........dWWW\n'.'OWNkl;','.................. .,.        ....cNWW\n,..,kWWW0dc.  ........'.......                ;KWW\nOl:lOWWWWWNd. ........'.  ....     .co,       lNWW\nWNNWWWWWWWWW0:....    .......    .  :KXx;.  .lXWWW\nWWWWWWWWWWXxxx:. ...  .............  'x0Od:,xNWWWW\nWWWWWWWWWWNd.  .,kK0d,......'''....  .;c'..';o0WWW\nWWWWWWWWWWWN0d:lKWWWNKx:...''''....  ,KWk'....,kWW\nWWWWWWWWWWWWWWWWWWWWWWWK:..'''....  ,kWWNc ....,OW\nWWWWWWWWWWWWWWWWWWWWWWW0;..'.....,ckNWWXd.  ....dW\nWWWWWWWWWWWWWWWWWWWWWWWXdc,... .clllll:'.   ...,kW\nWWWWWWWWWWWWWWWWWWWWWWWWWN0c'........... ......dNW\nWWWWWWWWWWWWWWWWWWWWNKO0NWWNk;...............'xNWW"
        elif enemy_type == 9:
                enemy_name = "Valkyrie"
                health_bot = random.randint(70,95)
                weakness = ["fire"]
                resist = ["phy"]
                absorb = ["ice"]
                enemy_class = "normal"
                enemy_art = "                              ',.. \n                        .',,'''''.     ....       \n                      ,xO0koc;,..  .cdk0KKKkl'    \n                     'x0Oxoc,..  ,o0XWMMWWNXX0l.  \n                     ,xxc;;,. .:d0KKXXK0Okxo:,.   \n                     .cxc,,;:ldxkxl:,'.....       \n     ..     ...''..   .oxlc:::;cll::c:'..   .     \n       ........,;;:cccclc;:;;:oc'.......',:c;.    \n       .............'.';:''',,,;,'',,'.  .,c;.    \n              .....',''.... .'.',,cddxo.   .;'    \n              .',,',''..',,'','''..':dc.    ;:    \n            ...''....',,,;,'''''::,,;;,.    ,c.   \n                ..',;;;,,,;;;'..co:..';,..  ,l.   \n                .';;;;:cclcllc,';l:'..   .  .c.  \n                .,,;:ccc:;;:looc,';:,'.   .  .:.   \n               .;:::;;;;::;,:c:;,,c:'        ;.   \n              .;;;;;,,;::;'.:lodc,,:'        '.   \n              ',,;,,,,,,,,,,;:ll:,'''.       ..   \n             .'',,,,,,'......;:;,,'.'.       ..  \n          ....''''',,''......',,''.'.         .   \n           ......'''''''...........'.             \n            .......'''''''''...''..               \n            ........''''''''......                \n             ........''''''..                     \n            ..   .....'..'...                     \n                .............                     \n                 ............                     \n                        .....                    \n                           ...                     "
        elif enemy_type == 10:
                enemy_name = "Legion"
                health_bot = random.randint(70,85)
                resist = ["fire","phy"]
                enemy_class = "normal"
                enemy_art = "                                 .' \n                                               ',               \n      .               ..  ..  .',,.               \n      ....''..   ....':;,;cl:'',...         .     \n         ...,:;:odl;,;lxxdolc,..,cl:,..   ...     \n           .:odkOd:;lxOKNXOddl;,'';;,;'..,;.      \n         .':cccll:,:oxxdooloxo:,......'..:,       \n         .;:;,''',;::cl:,'';c;'.....',..,,.       \n        .',,....,;;;cll:;;,';;,......'......      \n       ..'...',,,'';ll;'''''';;'............      \n       ..'''''''..':c;,,ccc,',;,....',,......    \n        ...'........';;:cllc::;,'....,;;;'....     \n       ......'''''''.'''''''''......',,,,...      \n        ......''''''..........,'....',:c;..       \n       ..........'.......'''.,:,'....,;;''.       \n          ..............'',,',;,,'......'..       \n             .............',,,'','.........       \n                  ......................          \n                  ....  ......        ..          \n                  ...                  .          \n                   .                             \n"
        elif enemy_type == 11:
                enemy_name = "Hanuman [Boss]"
                health_bot = random.randint(120,200)
                weakness = ["ice"]
                resist = ["phy"]
                enemy_class = "boss"
                enemy_art = "                                    .::',,,..,;...\n                              ...';::clcc:;'....  \n                    ..',;::clllcc:;'..:ldlc;      \n              .,:cldxxxdlc:;'..         ;dl:.     \n          .,cdkOOkdc;'..   ..           'oo:.     \n        ,oxOOxl:,..       .:,           'ool,     \n     .;dOkl;'.          ..':;.          ,ool'     \n    ,odc,.              .,:l:.          ,dxx;     \n  .cc,.                 .';c:,.         :kOk;     \n .'.                  .:oooc:cc;.     .lkOx:      \n                    ..:lcllcc;,,... .';:lc,      \n                     .,::clc;;:;.....cl...         \n         ..         .;:;clc:::;''',lxo.           \n      .'..;'        .;lccoollc;;,,lxxd.           \n       .c:ld;.;;',....;lolool:;;,:lddc.           \n     ...:xOxdkd;;lddolclxkxdo:,.,odxd,            \n     .':ddkxxkd:;clcoolclolc,. .codxc.            \n      .'..,:::;',lc;:oolc:::;',loool.            \n              ...'....:ollllllcoxd:.              \n                    .'coooll::cc:.                \n                     .:lccc;.....                 \n                     .;:,,;;,.':,.                \n                     'cl;;;;,.:xl.                \n                    ',c:..... 'c;                 \n            .:.   .:occ:......,l:.                \n           'xc   ,llcclolc;;,;ooo'                \n          .kO. .:ddxl:llccc::codx:                \n          cNk..;ddllollllllc:ldkxl.      ..       \n         .dM0looldolcllloxocldkOxd,     .:.       \n         .dXkodkxood;;loxxocoxOOxxc    .o:        \n          :ddl:ldkx;.;oxxololx00kkd.  'xo.        \n         .cool:clo, .:dkdcdkod00O0k' 'kk'         \n         .lkdlcol.  .cxkdcoxox0KOO0;.dXc          \n         'xOxdd:.   .lokkdoldkKKOO0lcXO.          \n         ;kkdc,..   'olok000kxOXOOKOONo           \n         ;OOko:,,,..;dooodxxdo0KOO00KXc           \n         .:llccclll:locccccccl0K0klckNc           \n          .l0l'',:ccllcllccc:l0XKx. ,0d           \n         .dX0,   ..:ol::c::::cdo;.   ;kl.         \n        :OXK:  ..   ,ccclll:;,'.      .odc'.      \n      'xXNKc   .,   .:lcldxo:,.         .cllc:,.  \n      .dX0;    ',   'cllodkkc,.             ..'.. \n       :x.     ';. .ccc;cxOx:.                    \n       ..      .c, .:l;.cO0d'                     \n                'l;.....okx;       ..,,,'.        \n                 .ll,..,lc:.   .'cdO0K00KOc.      \n                  .;odl:::;',lxkOOd:'...':l'      \n                     .:xdo;.','..                 \n                      :kOOl.                      \n                      :xxkd'                      \n                      :doddc.                     \n                     .colllo:.                    "
        elif enemy_type == 12:
                enemy_name = "Rangda"
                health_bot = random.randint(75,90)
                weakness = ["elec"]
                resist = ["phy"]
                absorb = ["fire"]
                enemy_art = "MMMMMMMMMMWKOkl:;:okkxxkdoxXWMMNXXWMMMMMMWWMMMMMMM\nMMMMMMMMWNXl...       ..  ,OWWNKNMMMWNXXXNWMMMMMMM\nMMMMMMMMWKl.   .'.        .cKXXWWNXKKKXNWWMMMMMMMM\nMMMMMMMMWXo... .;'..,'.   .oOxxk0KNWMMMMMMMMMMMMMM\nMMMMMMMN0l..'.......,......;:;;lkNMMMMMMMWWMMMMMMM\nMMMMMMMXc.....,;,'.....''''',';x0XXXXXNNNNWWMMMMMM\nMMWXNMMMk..',,'.,;;,......',.'oKWWWWMMMMMMMMMMMMMM\nMKO0KWMNo......':ldlc,.......'lkNMMMMMMMMMMMMMMMMM\nWOodkkkx:,'...;l:,,;:'...  .. .xWMMMMMMMMMMMMMMMMM\nN0O0Oo:;cc.   ..','....       ,0MMMMMMMMMMMMMMMMMM\nMMMMW0c,dk,    .......   ... .:xKWMMMMMMMMMMMMMMMM\nMMMMNk:,xKc... ..'',,.....,c'..:kXWMMMMMMMWKx0WMMM\nMMMWK0Oddk:';,',,locc,.,oxk0x,..cxkXWMMMMMXk::KMMM\nMMWXXNK0koodkxxl;cdxdc:oddocc,..lO0KXWWN0OkxdkNMMM\nMMNKWMXXXdk0occcllcc:,;lc:;;;ccc;;xkkOxc:l;.cXMMMM\nMWKXMMXKNOxOo;,,,............';;'.'cc:'.,...,0MMMM\nMXKWMMX0NNO0x,'....,;'..  .'. ..........;:;ckNMMMM\nWXNMMMNKNNXOc:c;....::'....,ooc,.',....c0XXXNWWWMM\nWNWMMMNXWWWk..;,.. .':c;'...cxkd:;::coxkkOKXXXNWMM\nMMMMMMWNWMMXl....'....',,,'':llox0Oxooodk0KXNWMMMM\nMMMMMMMWMMMMNkoc;c:'...,col:;,;c:l0WWWX00KNWMMMMMM\nMMMMMMMMMMMMWKKo.;lc. .,:cllodc;lc:cdkO0NNKNMMMMMM\nMMMMMMMMMMMMWXXO,....';::;,..l0xccc::cxKXxdKXWMMMM\nMMMMMMMMMMMMMNNWXkolk0l,loc..,kX0xlcol:;,':x0NMMMM\nMMMMMMMMMMMMMMWMMMWXKXk;''.'cdx0WN0klclc::oOXWMMMM"
        elif enemy_type == 13:
                enemy_name = "MarKnarf"
                health_bot = random.randint(150,300)
                weakness = ["fire","phy","ice","wind","elec"]
                enemy_class = "boss"
                enemy_art = "             ...'',,,,,,,,,,,'...\n      .....',,,;;;;;;;;;;;;;;;;;;,'..     .....   \n    .,;;;;;'...,;;;;;;;;;;;;;;;;;;,',,'..';;;;'   \n   .,;;;;;;'..',;;;;;;;;;;;;;;;,,,. .';;;;,'...   \n     ..',;;,'...,;;;;;;;;;;;;,.. ....,;;,.        \n       .,;;,.   ';;;;;;;;;;;;'.   .,;;;;'         \n      .';;;;'..','..',,,'',,;,'...';;;;;,.        \n     .';;;;;;;;;,.  . ...  .;;;;;;;;;;;;;,.       \n     .,;;;;;;;;;,.. . .    ';;;;;;;;;;;;;,.       \n      .;;;;;;;;;;;,,,,'...';;;;;;;;;;;;;,.       \n        .,;;;;;;;;;;;;;;;;;;;;;;;;;;;;;,'.         \n         ....''',,,,,,,,;;;,,,,,''....            \n                        ...                       "
        elif enemy_type == 14:
                enemy_name = "Jack Frost"
                health_bot = random.randint(50,60)
                weakness = ["fire"]
                absorb = ["ice"]
                enemy_art = "                           .',.\n                                           .''';:'                   \n                   ....''.'';,.                   \n                  .......''','.                   \n                 ..     ...''..            ....   \n                      ..,,,;:,',cc;'.   ..';;,..  \n         ;;         ..;loddOKOxdxxoc;...',,'....  \n  .dxc. .xO'       .;lkKXXX0x0NNXKOdoo:''.......  \n  ..:dxl;dKl     .'lkKNWNXd. :XWNXO0KKx;.... .'.  \n,dxdllkNK0XO,   .,oKNNNWXOc.'xNWO;.:0XOo,..  .'.. \n.',:lkXXKXNKo. .'dKN0kkk0XKO0NWNo. cKNKx:.   .... \n .cod0NXKXX0x,..:0XXl   .',,,:oO0xkKNXXOc.      . \n  ...,:lx0KKOl..cOKXx.         .:lkKXKKk:..       \n         ,dKKOc.,xOKKo.           .;xOOd;.        \n           ;x0O:.:dkO0kl,..       .,lxdc'.        \n          ..';::..,ldxkOkkdlc:;;:coddlc,..        \n           ...''....,cloddddxxxddoolc;....        \n             .,,',::'.',,;;::ccc:;,'.   ...       \n           ..'..';ll;;,............        .      \n         .,,,',;:cll;,,,'''...........            \n        .,..';lxk0Ol,.''..';:;..........          \n           .:x0XNNKo'...,;:oxd:...',.             \n           .ok0XXNXd'.';lod0XKx:..,cdl'           \n           .:dxOKXXx;;lok0KXXX0l,.'cOX0xl::;,.    \n            .;ldxkOxdddx00000Oko,...c0XK0KOkxo'   \n              .,clooooodddddool:..  .:k0xl::ll,   \n               .:olc:;;::cccc:;'.     .;ox,       \n                :OOd;.  .:lddl'          '.       \n                .cdc,.  .'lOOo,.                  \n           .''....'..     .:c,.                   \n          .';;''.....      .....'::,.             \n           ........         .....''..             \n             .                  ....              \n                                 .                "
        elif enemy_type == 15:
                enemy_name = "Yoshitsune [Boss]"
                health_bot = random.randint(100,120)
                resist = ["phy","fire"]
                absorb = ["elec"]
                enemy_class = "normal"
                enemy_art = "MMMMMMMMMMMMMMMMMMMMMMMMMMMWWWMMMMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMNXK000OkkO0KWMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMN0kkdc::'',;;:oOKXXNWMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMW0kx:'''.. ......:OXNWMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMWOc'.'....:dO0OxoxNMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMW0:.';:;,.'lONMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMNx,...',cdc'.,d0XWMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMWKd,.....,;ldc,',o0NMMMMMMMMMMMMMM\nMMMMMMMMMMMMWWN0xd;..'.....'cdl,',oKWMMMWWMMMMMMMM\nMMMMMMMMMMMWOlcdkl,cc,.....',cxo,'.':lONKKMMMMMMMM\nMMMMMMMMMWXx:,lkc:ll;...,,,..;dd;...  cKOKMMMMMMMM\nMMMMMMMMXxlc,';clOx,...:oc:'.'cc''.. .xOOWMMMMMMMM\nMMMMMMNkldKXo..',:c'...;c:,..':c,.. .oOkXMMMMMMMMM\nMMMMMMN00WMMWOc;;:c,.....,,'.';:'.;d0Kk0MMMMMMMMMM\nMMMMMMMMMMMMMMWNXXKl..':;,'.':;,'lNMNkOWMMMMMMMMMM\nMMMMMMMMMMMMMMMMMNx'..,ddc;.'',:;oNNkONMMMMMMMMMMM\nMMMMMMMMMMMMMMMW0:....;oOko,...;;;dxkNMMMMMMMMMMMM\nMMMMMMMMMMMMMMXo'.;:,',cxOxc'..';'.cKMMMMMMMMMMMMM\nMMMMMMMMMMMMXx,.;odc'.',lkkd:'..';,c0WMMMMMMMMMMMM\nMMMMMMMMMMWk' .oOOo,..';okkxc'..,xXOoxXMMMMMMMMMMM\nMMMMMMMMMWd..:OKKk:,..';lddd:'..'OMWKdo0WMMMMMMMMM\nMMMMMMMMMWx,oXNXOc;;''';ldl;,''..oWMMNklkNMMMMMMMM\nMMMMMMMMMMWKXNX0d;;:,...;:;.....,xWMMMW0lxNMMMMMMM\nMMMMMMMMMMNXNKOOko:;,. ........lXWMMMMMW0okWMMMMMM\nMMMMMMMMMMNOxxdk0Oc'',,',,.....xMMMMMMMMMXKWMMMMMM\nMMMMMMMMMMMXxollll,',;,'','...cKMMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMNXXNNKxc,''''''...dWMMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMWX0xc,.....oWMMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMNko;;dc,cOMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMWWOclo''OMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMWd...:XMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMWk.. ;KMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMWk,.,kWMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMNKxocdNMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMMXxc.'0MMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMWk,,c0WMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMMXl,dNMMMMMMMMMMMMMMMMMMM\nMMMMMMMMMMMMMMMMMMMMMMMMMWKxOWMMMMMMMMMMMMMMMMMMMM"
        elif enemy_type == 16:
                enemy_name = "Surt"
                health_bot = random.randint(75,100)
                resist = ["phy"]
                weakness = ["ice"]
                absorb = ["fire","elec"]
                enemy_class = "normal"
                enemy_art = "MMMMMMMMMMMMMMMMMMMMWNXKNWMMNXNKxxXMMMN0kxxdONWWMM\nMMMMMMMMMMMMMMMMMMNkl:;';oOMMMMNO0WMMNkllodlokkk0N\nMMMMMMMMMMMMMMMMMNo.,;... ;KMMW0dOK0Oxolloodxdlod0\nMMMMMMMMMMMMMMMMMNc.,c,....cXMWXOkkdlllcloxxlcooxN\nMMMMMMMMMMMMMMMMMWd..''..'..xMMMMMWXOdlclodc;lod0N\nMMMMMMMMMMMMMMMMMMk...,'....;KMMMMMWXklodxdoodkKNM\nMMMMMMMMMMMMMMMMMMO,.....''.'OMMMMNK0xodoldkk0NMMM\nMMMMMMMMMMMMMMMMMMWo.  ..''.'OMMMW0xxxdooxkOXNMMMM\nMMMMMMMMMMMMMMMMMMX:...    ;OWMMW0kOkdcldxOKXWMMMM\nMMMMMMMMMMMMMMMMWKo..''.  .kMMMMXOOkl;cdxx0KNMMMMM\nMMMMMMMMMMMMMXkc,.,..'.....:kNMMNKklcoxOO0XWMMMMMM\nMMMMMMMMMWWNOc''..'....     .c0KOOdldxOKNWMMMMMMMM\nMMMMMMMWKOkd:,,,.......    ':dOOkxdx0XWMMMMMMMMMMM\nMMMMMMWOool:.............,c0XKkddcl0WMMMMMMMMMMMMM\nMMMMMMNo,;'.    ...... .lkOK0xllc.,KMMMMMMMMMMMMMM\nMMMMMNx'.......',,'....ckOO0koo:. .;OWMMMMMMMMMMMM\nMMMMXd,............   .oKKKKkkk;.....oXMMMMMMMMMMM\nMMW0:....             'xKKKKKXXl..'...cXMMMMMMMMMM\nMWk,..,;.      ... .'ck0KK0KXWMXc..'...:KMMMMMMMMM\nW0c.....      ....;d0KKKkdlkWMMMNkc'.  .,kNMMMMMMM\nkc;.         ....:0XXXXXl..xMMMMMMXx;.....oNMMMMMM\n'......       ...;kXKOo:. .xMMMMMNkdl'.....lXMMMMM\n'..,','.      ....,cl,. ...:XMMMMMWW0c..  .oNMMMMM\n0d;':c,..   ..''... ...     cXMMMMMNkl'..'dNMMMMMM\nMMNx;,'.....';,'...  ..     .cXMMMMMWX0O0XWMMMMMMM\nMMMMXko:,..........          .:0WMMMMMMMMMMMMMMMMM\nMMMMMMMWXOd,....      ..       'xNMMMMMMMMMMMMMMMM\nMMMMMMMMMWO:. ....    ..       ..cKWMMMMMMMMMMMMMM\nMMMMMMMMNx,.  .'..            ..,',xNMMMMMMMMMMMMM\nMMMMMMMMXo,. .'l:...        .....'..lXMMMMMMMMMMMM\nMMMMMMMMMN0; .;l:..         ... ..;:,cKMMMMMMMMMMM\nMMMMMMMMKo;...,ol,.. .,'     .....':c,:0MMMMMMMMMM\nMMMMMMMX:.'....;;.....o:           .;:.,0MMMMMMMMM\nMMMMMMXc..'. .........d:           .... ,0MMMMMMMM\nMMMMMXl.... .'....'. .kl        ....... .oWMMMMMMM\nMMMMWd..  ...,...... .Od.        ..';'.  cNMMMMMMM\nMMMMWo.. .....       :Xo.... ......    ...xWMMMMMM\nMMMMWo.......  ..  .:KMKo::cccol,..   .,'.;KMMMMMM\nMMMMMNK000kc'..'.  :XMMMMWWWWMMW0dc;,''cxx0NMMMMMM\nMMMMMMMMMMMW0:... .kMMMMMMMMMMMMMMWWNXKXWMMMMMMMMM"
        elif enemy_type == 0:
                enemy_name = "Walter Hartwell White [Boss]"
                health_bot = random.randint(150,200)
                weakness = ["fire"]
                resist = ["phy"]
                absorb = ["ice"]
                enemy_class = "boss"
                enemy_art = ";;;:::::::::::cccccclllllllllllllllllllllllllllloo\n::::::::::cccccc:;,'''''''',,;:clllllllllllllooooo\n:::::::ccccc:,..              ..,:lolllloooooooooo\n:cccccccclc,                   ...cooooooooooooddd\nccccccclll,                    ...;odddddddddddddd\nccccllllol'                   ....'oxxxxxxxxxxxxxx\nlllllooodo'                     ...'::clodxkkkxxxx\nloooolc:;,.                             ..;kXKOkkk\noooc'.              ..........            .xNXKOO0\nodd,         .',;:clllcccccc::,'...     .;dKNNWNNW\ndxkd;.     .,cloodddddolcclolc;,'.,. 'cxKXXXXXXXXX\ndxxkOko:,...;cllll::::;;;:;;;,....'':0XXNNNNNWWWWW\nkkxxkkkOOoll::::;,,'..',;:;...''...;xNNNNNNNWWWWWW\nOkkkkkkO0xolccllc:llccc::lc'..',,;loOWNXKKKKKNNXNN\nOOOO0000KKd:ccldoooollc:ccc,...,;::dKNNXXXXXXXXXKK\n0000KKKKXXOoc::ldddolcc::cc,...';;;kXKXKKKKXXXXXXK\n00OOOOOO0KK0xo:clodoc:;'','.....,;l0XKKKKKXXXXXXXN\nkkkkkkkO0KKKKOl:llc;....  .......,dXNXXXXXXXXXXXNN\nxxxkkkkOOO0Od:;:cl:. .,,''''.....;kNXKKXXXXXXXXXXX\noooodddxxdc'. '::c;...,,.........;clllccccclllllll\n::c:;;:;,.    .:cc;. .........  ...,,,;;,,,;;;:;;:\n.''.....       .:l:'.......   ... .'',:c:,''':c;;;\n'....           .'::,'...     .;.  ...;:'.....'',;\n.                 ..,;,..... .,'   .............':\n                .   .';;;:;...,.   ..............'\n                     .,:,'..  .    .......  ......\n                             .      .......   ....\n                                    .......    .  \n                                   ..........   . \n                                    .    ..     ..\n                       .                        .."

        #___________Intro___________

        max_health_bot = health_bot
        print("="*50+"\n                    Ambush!!!\n"+"="*50)
        print(enemy_art)
        print("="*50)
        print("You encounter %s (%d Hp)"%(enemy_name,health_bot))
        
        #___________Function___________

        def func_basic_attack(damage):
                print("You attacked enemy for %d damage"%(damage))
                global health_bot
                health_bot = health_bot - damage
        
        def func_bonus_attack(damage,onemore,max_health_bot):
                global health_bot
                print("You attacked enemy for %d damage"%(damage+10))
                health_bot = health_bot - (damage+10)
                if onemore == 1:
                        if health_bot > 0:
                                print("You got 1 More turn")
                        print("-"*50)
                        print("Enemy Health %d/%d"%(health_bot,max_health_bot))
                print("-"*50)

        def func_bot_attack(damage_bot):
                print("Enemy attacked you for %d damage"%(damage_bot))
                global health
                health = health - damage_bot

        def func_bot_bonus(damage_bot,onemore):
                print("Enemy attacked you for %d damage"%(damage_bot+15))
                if onemore == 1:
                        print("Enemy got 1 More turn")
                global health
                health = health - (damage_bot+15)

        def func_damage(enemy_class):
                global damage_bot
                if enemy_class.lower() == "weak":
                        damage_bot = random.randint(15,20)
                elif enemy_class.lower() == "normal":
                        damage_bot = random.randint(20,35)
                elif enemy_class.lower() == "boss":
                        damage_bot = random.randint(25,45)

        def func_resist(damage):
                print("Enemy Resist to this Attack!!!")
                print("You attacked enemy for %d damage"%(damage//3))
                global health_bot
                health_bot = health_bot - (damage//3)

        def func_absorb(damage,max_health_bot):
                print("Enemy Absorb to this Attack!!!")
                print("Enemy Absorb Attack for %d damage"%(damage))
                global health_bot
                if health_bot + damage > max_health_bot:
                        health_bot = max_health_bot
                else:
                        health_bot = health_bot + damage     

        #___________Main Game___________

        while health > 0 and health_bot > 0:
                #___________Player___________
                if turn == "1":
                        while turn == "1":
                                print("="*50)
                                print("What would you do?")
                                print("Enter '1' for Physical Attack (Cost %d HP)\nEnter '2' for Healing (Cost 1 Healing item)\nEnter '3' for Fire Attack (Cost %d MP)\nEnter '4' for Ice Attack (Cost %d MP)\nEnter '5' for Wind Attack (Cost %d MP)\nEnter '6' for Elec Attack (Cost %d MP)"%(phy_cost,mana_cost,mana_cost,mana_cost,mana_cost))
                                print("="*50)
                                print("   HP = %d/%d | MP = %d/%d | HP item(s) = %d/%d "%(health,max_health,mana,max_mana,item_cnt,item_max))
                                print("="*50)
                                move = input("Enter Command: ")
                                print("="*50)
                                print(enemy_art)
                                print("="*50)
                                #___________Atk___________ 
                                if move == "1":
                                        health = health - phy_cost
                                        damage = random.randint(10,25)
                                        change = random.randint(0,100)
                                        print("-"*50)
                                        if change == 0 or change == 1 or change == 2 or change == 3 or change == 4:
                                                print("You missed!!!")
                                        elif "phy" in weakness:
                                                print("You hit it's Weakness!!!")
                                                if onemore == 1:                                                        
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        elif "phy" in resist:
                                                func_resist(damage)
                                        elif "phy" in absorb:
                                                func_absorb(damage,max_health_bot)
                                        elif change == 5 or change == 6 or change == 7:
                                                print("You hit with Critical!!!")
                                                if onemore == 1:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        else:
                                                func_basic_attack(damage)
                                #___________Heal___________ 
                                elif move == "2":
                                        if item_cnt > 0:
                                                healing = random.randint(25,40)
                                                if health + healing > 100:
                                                        healing = max_health - health
                                                        health = 100
                                                        print("-"*50+"\nYou healed for %d HP"%(healing))
                                                else:
                                                        health = health + healing
                                                        print("-"*50+"\nYou healed for %d HP"%(healing))                                                        
                                                item_cnt = item_cnt - 1
                                        else:
                                                print("Out of Healing!!!") 
                                                continue
                                #___________Out of Mana___________ 
                                elif move == "3" and mana <= 0 or move == "4" and mana <= 0 or move == "5" and mana <= 0 or move == "6" and mana <= 0:
                                        print("Out of Mana!!!")
                                        continue
                                #___________Fire___________ 
                                elif move == "3":
                                        mana = mana - mana_cost
                                        damage = random.randint(5,15)
                                        change = random.randint(0,100)
                                        print("-"*50)
                                        if change == 0 or change == 1 or change == 2 or change == 3 or change == 4:
                                                print("You missed!!!")
                                        elif "fire" in weakness:
                                                print("You hit it's Weakness!!!")
                                                if onemore == 1:                                                        
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        elif "fire" in resist:
                                                func_resist(damage)
                                        elif "fire" in absorb:
                                                func_absorb(damage,max_health_bot)
                                        elif change == 5 or change == 6 or change == 7:
                                                print("You hit with Critical!!!")
                                                if onemore == 1:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        else:
                                                func_basic_attack(damage)
                                #___________Ice___________ 
                                elif move == "4":
                                        mana = mana - mana_cost
                                        damage = random.randint(5,15)
                                        change = random.randint(0,100)
                                        print("-"*50)
                                        if change == 0 or change == 1 or change == 2 or change == 3 or change == 4:
                                                print("You missed!!!")
                                        elif "ice" in weakness:
                                                print("You hit it's Weakness!!!")
                                                if onemore == 1:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        elif "ice" in resist:
                                                func_resist(damage)
                                        elif "ice" in absorb:
                                                func_absorb(damage,max_health_bot)
                                        elif change == 5 or change == 6 or change == 7:
                                                print("You hit with Critical!!!")
                                                if onemore == 1:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        else:
                                                func_basic_attack(damage)
                                #___________Wind___________
                                elif move == "5":
                                        mana = mana - mana_cost
                                        damage = random.randint(5,15)
                                        change = random.randint(0,100)
                                        print("-"*50)
                                        if change == 0 or change == 1 or change == 2 or change == 3 or change == 4:
                                                print("You missed!!!")
                                        elif "wind" in weakness:
                                                print("You hit it's Weakness!!!")
                                                if onemore == 1:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        elif "wind" in resist:
                                                func_resist(damage)
                                        elif "wind" in absorb:
                                                func_absorb(damage,max_health_bot)
                                        elif change == 5 or change == 6 or change == 7:
                                                print("You hit with Critical!!!")
                                                if onemore == 1:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        else:
                                                func_basic_attack(damage)
                                #___________Elec___________
                                elif move == "6":
                                        mana = mana - mana_cost
                                        damage = random.randint(5,15)
                                        change = random.randint(0,100)
                                        print("-"*50)
                                        if change == 0 or change == 1 or change == 2 or change == 3 or change == 4:
                                                print("You missed!!!")
                                        elif "elec" in weakness:
                                                print("You hit it's Weakness!!!")
                                                if onemore == 1:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        elif "elec" in resist:
                                                func_resist(damage)
                                        elif "elec" in absorb:
                                                func_absorb(damage,max_health_bot)
                                        elif change == 5 or change == 6 or change == 7:
                                                print("You hit with Critical!!!")
                                                if onemore == 1:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                                        onemore = 2
                                                        if health_bot <= 0:
                                                                break
                                                        else:
                                                                continue
                                                else:
                                                        func_bonus_attack(damage,onemore,max_health_bot)
                                        else:
                                                func_basic_attack(damage)
                                #___________Else___________                                 
                                else:
                                        print("Invaid command!!!")
                                        continue
                                onemore = 1
                                turn = "2"
                #___________Enemy___________                                            
                if turn == "2":
                        move_bot = random.randint(1,2)
                        if move_bot == 1:
                                func_damage(enemy_class)
                                change = random.randint(0,100)
                                if change == 0 or change == 1 or change == 2 or change == 3 or change == 4:
                                        print("Enemy missed!!!")
                                elif change == 5 or change == 6 or change == 7:
                                        print("Enemy hit you with Critical!!!")
                                        if onemore == 1:
                                                func_bot_bonus(damage_bot,onemore)
                                                onemore = 2
                                                continue
                                        else:
                                                func_bot_bonus(damage_bot,onemore)
                                else:
                                        func_bot_attack(damage_bot)
                        else:
                                if item_bot > 0:
                                        if health_bot + 20 > max_health_bot:
                                                healing = max_health_bot - health_bot
                                                health_bot = max_health_bot 
                                                print("Enemy healed for %d HP"%(healing))
                                        else:
                                                healing = random.randint(10,20)
                                                health_bot = health_bot + healing
                                                print("Enemy healed for %d HP"%(healing))
                                        item_bot = item_bot - 1
                                else:
                                        func_damage(enemy_class)
                                        change = random.randint(0,100)
                                        if change == 0 or change == 1 or change == 2 or change == 3 or change == 4:
                                                print("Enemy missed!!!")
                                        elif change == 5 or change == 6 or change == 7:
                                                print("Enemy hit you with Critical!!!")
                                                if onemore == 1:
                                                        func_bot_bonus(damage_bot,onemore)
                                                        onemore = 2
                                                        continue
                                                else:
                                                        func_bot_bonus(damage_bot,onemore)
                                        else:
                                                func_bot_attack(damage_bot)
                        onemore = 1
                        turn = "1"
                        print("-"*50+"\nYour Health %d/%d Hp \nEnemy Health %d/%d Hp\n"%(health,max_health,health_bot,max_health_bot)+"-"*50)                                                  
                        continue

        #___________End Game___________

        print("="*50)
        if health <= 0:
                print("\n#     #   \n #   #   ####  #    # \n  # #   #    # #    # \n   #    #    # #    # \n   #    #    # #    # \n   #    #    # #    # \n   #     ####   ####  \n                            ###\n#       ####   ####  ###### ### \n#      #    # #      #      ### \n#      #    #  ####  #####   #  \n#      #    #      # #          \n#      #    # #    # #      ### \n######  ####   ####  ###### ### \n")
        elif health_bot <= 0:
                print("\n#     #                  #     #          ###\n #   #   ####  #    #    #  #  # # #    # ### \n  # #   #    # #    #    #  #  # # ##   # ### \n   #    #    # #    #    #  #  # # # #  #  #  \n   #    #    # #    #    #  #  # # #  # #     \n   #    #    # #    #    #  #  # # #   ## ### \n   #     ####   ####      ## ##  # #    # ### \n")
        print("="*50)
        repeat = str(input("Play again? \nEnter 'Yes' or 'No' : "))
        while repeat.lower() not in ("yes","no","y","n"):
                repeat = str(input("Invalid! Please Enter 'Yes' or 'No' : "))
        print("="*50)
        if repeat.lower() in ("no","n"):
                print("              Thank you for playing!\n                   Created by\n     1-65-07-0713-4 Papangkorn Aunsirichai \n     1-65-07-0804-1 Suvijug Tangchutaveesub\n"+"="*50)
                break