# Generated from d:/QuangVinh/HCMUT/THIRD-YEAR/PPL/ASS/Ass-1/initial/initial/src/main/minigo/parser/MiniGo.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,64,437,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,1,0,4,0,60,8,0,11,0,12,0,61,1,0,1,0,1,1,1,1,
        1,1,1,1,3,1,70,8,1,1,2,1,2,1,2,5,2,75,8,2,10,2,12,2,78,9,2,1,2,1,
        2,1,2,1,2,1,2,1,2,5,2,86,8,2,10,2,12,2,89,9,2,1,2,3,2,92,8,2,1,2,
        1,2,1,2,1,2,5,2,98,8,2,10,2,12,2,101,9,2,1,2,3,2,104,8,2,1,2,1,2,
        1,2,1,2,1,2,3,2,111,8,2,1,2,1,2,1,3,1,3,1,3,1,3,1,3,1,3,1,4,1,4,
        1,4,1,4,3,4,125,8,4,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,136,
        8,5,1,6,1,6,1,6,1,6,5,6,142,8,6,10,6,12,6,145,9,6,1,6,1,6,1,7,1,
        7,1,7,1,7,1,7,5,7,154,8,7,10,7,12,7,157,9,7,1,7,1,7,3,7,161,8,7,
        1,7,1,7,1,8,1,8,1,8,1,8,1,8,1,8,5,8,171,8,8,10,8,12,8,174,9,8,1,
        8,1,8,1,8,1,9,1,9,1,9,1,9,1,9,3,9,184,8,9,1,9,1,9,3,9,188,8,9,1,
        9,5,9,191,8,9,10,9,12,9,194,9,9,1,9,1,9,1,9,1,10,1,10,1,10,1,10,
        1,10,3,10,204,8,10,1,10,1,10,1,10,3,10,209,8,10,1,10,1,10,3,10,213,
        8,10,1,10,1,10,1,11,1,11,1,11,5,11,220,8,11,10,11,12,11,223,9,11,
        1,12,1,12,1,12,5,12,228,8,12,10,12,12,12,231,9,12,1,12,1,12,1,13,
        1,13,1,13,1,13,1,13,1,13,3,13,241,8,13,1,14,1,14,1,14,4,14,246,8,
        14,11,14,12,14,247,1,14,3,14,251,8,14,1,14,3,14,254,8,14,1,15,1,
        15,1,15,1,15,5,15,260,8,15,10,15,12,15,263,9,15,1,15,1,15,1,15,3,
        15,268,8,15,1,15,1,15,1,15,3,15,273,8,15,5,15,275,8,15,10,15,12,
        15,278,9,15,3,15,280,8,15,1,15,1,15,1,16,1,16,5,16,286,8,16,10,16,
        12,16,289,9,16,1,16,1,16,3,16,293,8,16,1,17,1,17,1,18,1,18,1,18,
        1,18,1,18,1,18,1,18,1,18,3,18,305,8,18,1,19,1,19,1,19,1,19,3,19,
        311,8,19,1,20,1,20,1,20,1,20,1,20,3,20,318,8,20,1,21,1,21,1,21,1,
        21,1,21,3,21,325,8,21,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,
        22,1,22,3,22,337,8,22,1,22,1,22,3,22,341,8,22,1,22,1,22,1,22,3,22,
        346,8,22,1,22,1,22,1,23,1,23,1,23,1,24,1,24,1,24,1,25,1,25,3,25,
        358,8,25,1,25,1,25,1,26,1,26,1,26,3,26,365,8,26,1,26,1,26,3,26,369,
        8,26,1,26,1,26,3,26,373,8,26,1,27,1,27,1,27,1,27,1,27,1,27,1,27,
        1,27,1,27,1,27,1,27,3,27,386,8,27,1,27,1,27,3,27,390,8,27,1,27,1,
        27,1,27,1,27,1,27,1,27,3,27,398,8,27,1,27,3,27,401,8,27,1,27,1,27,
        1,27,1,27,1,27,1,27,1,27,3,27,410,8,27,1,27,1,27,1,27,1,27,1,27,
        1,27,1,27,1,27,1,27,1,27,1,27,1,27,5,27,424,8,27,10,27,12,27,427,
        9,27,1,28,1,28,1,28,5,28,432,8,28,10,28,12,28,435,9,28,1,28,0,1,
        54,29,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,
        42,44,46,48,50,52,54,56,0,7,2,0,59,59,63,63,2,0,50,50,52,52,1,0,
        18,23,1,0,29,31,1,0,32,33,1,0,34,39,1,0,40,41,492,0,59,1,0,0,0,2,
        69,1,0,0,0,4,71,1,0,0,0,6,114,1,0,0,0,8,120,1,0,0,0,10,126,1,0,0,
        0,12,137,1,0,0,0,14,148,1,0,0,0,16,164,1,0,0,0,18,178,1,0,0,0,20,
        198,1,0,0,0,22,216,1,0,0,0,24,224,1,0,0,0,26,240,1,0,0,0,28,245,
        1,0,0,0,30,255,1,0,0,0,32,283,1,0,0,0,34,294,1,0,0,0,36,304,1,0,
        0,0,38,306,1,0,0,0,40,317,1,0,0,0,42,319,1,0,0,0,44,326,1,0,0,0,
        46,349,1,0,0,0,48,352,1,0,0,0,50,355,1,0,0,0,52,361,1,0,0,0,54,409,
        1,0,0,0,56,428,1,0,0,0,58,60,3,36,18,0,59,58,1,0,0,0,60,61,1,0,0,
        0,61,59,1,0,0,0,61,62,1,0,0,0,62,63,1,0,0,0,63,64,5,0,0,1,64,1,1,
        0,0,0,65,70,3,4,2,0,66,70,3,6,3,0,67,70,3,8,4,0,68,70,3,20,10,0,
        69,65,1,0,0,0,69,66,1,0,0,0,69,67,1,0,0,0,69,68,1,0,0,0,70,3,1,0,
        0,0,71,76,5,1,0,0,72,73,5,50,0,0,73,75,5,2,0,0,74,72,1,0,0,0,75,
        78,1,0,0,0,76,74,1,0,0,0,76,77,1,0,0,0,77,79,1,0,0,0,78,76,1,0,0,
        0,79,110,5,50,0,0,80,91,3,26,13,0,81,87,5,3,0,0,82,83,3,54,27,0,
        83,84,5,2,0,0,84,86,1,0,0,0,85,82,1,0,0,0,86,89,1,0,0,0,87,85,1,
        0,0,0,87,88,1,0,0,0,88,90,1,0,0,0,89,87,1,0,0,0,90,92,3,54,27,0,
        91,81,1,0,0,0,91,92,1,0,0,0,92,104,1,0,0,0,93,99,5,3,0,0,94,95,3,
        54,27,0,95,96,5,2,0,0,96,98,1,0,0,0,97,94,1,0,0,0,98,101,1,0,0,0,
        99,97,1,0,0,0,99,100,1,0,0,0,100,102,1,0,0,0,101,99,1,0,0,0,102,
        104,3,54,27,0,103,80,1,0,0,0,103,93,1,0,0,0,104,111,1,0,0,0,105,
        106,5,3,0,0,106,111,3,28,14,0,107,108,5,50,0,0,108,109,5,3,0,0,109,
        111,3,14,7,0,110,103,1,0,0,0,110,105,1,0,0,0,110,107,1,0,0,0,111,
        112,1,0,0,0,112,113,7,0,0,0,113,5,1,0,0,0,114,115,5,4,0,0,115,116,
        5,50,0,0,116,117,5,3,0,0,117,118,3,54,27,0,118,119,7,0,0,0,119,7,
        1,0,0,0,120,121,5,5,0,0,121,124,5,50,0,0,122,125,3,16,8,0,123,125,
        3,18,9,0,124,122,1,0,0,0,124,123,1,0,0,0,125,9,1,0,0,0,126,127,5,
        50,0,0,127,135,5,6,0,0,128,136,5,52,0,0,129,136,5,53,0,0,130,136,
        5,54,0,0,131,136,5,48,0,0,132,136,5,46,0,0,133,136,3,28,14,0,134,
        136,3,12,6,0,135,128,1,0,0,0,135,129,1,0,0,0,135,130,1,0,0,0,135,
        131,1,0,0,0,135,132,1,0,0,0,135,133,1,0,0,0,135,134,1,0,0,0,136,
        11,1,0,0,0,137,138,5,57,0,0,138,143,3,54,27,0,139,140,5,2,0,0,140,
        142,3,54,27,0,141,139,1,0,0,0,142,145,1,0,0,0,143,141,1,0,0,0,143,
        144,1,0,0,0,144,146,1,0,0,0,145,143,1,0,0,0,146,147,5,58,0,0,147,
        13,1,0,0,0,148,149,5,50,0,0,149,160,5,57,0,0,150,151,3,10,5,0,151,
        152,5,2,0,0,152,154,1,0,0,0,153,150,1,0,0,0,154,157,1,0,0,0,155,
        153,1,0,0,0,155,156,1,0,0,0,156,158,1,0,0,0,157,155,1,0,0,0,158,
        161,3,10,5,0,159,161,1,0,0,0,160,155,1,0,0,0,160,159,1,0,0,0,161,
        162,1,0,0,0,162,163,5,58,0,0,163,15,1,0,0,0,164,165,5,7,0,0,165,
        172,5,57,0,0,166,167,5,50,0,0,167,168,3,26,13,0,168,169,7,0,0,0,
        169,171,1,0,0,0,170,166,1,0,0,0,171,174,1,0,0,0,172,170,1,0,0,0,
        172,173,1,0,0,0,173,175,1,0,0,0,174,172,1,0,0,0,175,176,5,58,0,0,
        176,177,7,0,0,0,177,17,1,0,0,0,178,179,5,8,0,0,179,192,5,57,0,0,
        180,181,5,50,0,0,181,183,5,9,0,0,182,184,3,22,11,0,183,182,1,0,0,
        0,183,184,1,0,0,0,184,185,1,0,0,0,185,187,5,10,0,0,186,188,3,26,
        13,0,187,186,1,0,0,0,187,188,1,0,0,0,188,189,1,0,0,0,189,191,7,0,
        0,0,190,180,1,0,0,0,191,194,1,0,0,0,192,190,1,0,0,0,192,193,1,0,
        0,0,193,195,1,0,0,0,194,192,1,0,0,0,195,196,5,58,0,0,196,197,7,0,
        0,0,197,19,1,0,0,0,198,203,5,11,0,0,199,200,5,9,0,0,200,201,5,50,
        0,0,201,202,5,50,0,0,202,204,5,10,0,0,203,199,1,0,0,0,203,204,1,
        0,0,0,204,205,1,0,0,0,205,206,5,50,0,0,206,208,5,9,0,0,207,209,3,
        22,11,0,208,207,1,0,0,0,208,209,1,0,0,0,209,210,1,0,0,0,210,212,
        5,10,0,0,211,213,3,26,13,0,212,211,1,0,0,0,212,213,1,0,0,0,213,214,
        1,0,0,0,214,215,3,32,16,0,215,21,1,0,0,0,216,221,3,24,12,0,217,218,
        5,2,0,0,218,220,3,24,12,0,219,217,1,0,0,0,220,223,1,0,0,0,221,219,
        1,0,0,0,221,222,1,0,0,0,222,23,1,0,0,0,223,221,1,0,0,0,224,229,5,
        50,0,0,225,226,5,2,0,0,226,228,5,50,0,0,227,225,1,0,0,0,228,231,
        1,0,0,0,229,227,1,0,0,0,229,230,1,0,0,0,230,232,1,0,0,0,231,229,
        1,0,0,0,232,233,3,26,13,0,233,25,1,0,0,0,234,241,5,12,0,0,235,241,
        5,13,0,0,236,241,5,47,0,0,237,241,5,14,0,0,238,241,5,50,0,0,239,
        241,3,28,14,0,240,234,1,0,0,0,240,235,1,0,0,0,240,236,1,0,0,0,240,
        237,1,0,0,0,240,238,1,0,0,0,240,239,1,0,0,0,241,27,1,0,0,0,242,243,
        5,15,0,0,243,244,7,1,0,0,244,246,5,16,0,0,245,242,1,0,0,0,246,247,
        1,0,0,0,247,245,1,0,0,0,247,248,1,0,0,0,248,250,1,0,0,0,249,251,
        3,26,13,0,250,249,1,0,0,0,250,251,1,0,0,0,251,253,1,0,0,0,252,254,
        3,30,15,0,253,252,1,0,0,0,253,254,1,0,0,0,254,29,1,0,0,0,255,279,
        5,57,0,0,256,257,3,30,15,0,257,258,5,2,0,0,258,260,1,0,0,0,259,256,
        1,0,0,0,260,263,1,0,0,0,261,259,1,0,0,0,261,262,1,0,0,0,262,264,
        1,0,0,0,263,261,1,0,0,0,264,280,3,30,15,0,265,268,3,14,7,0,266,268,
        3,54,27,0,267,265,1,0,0,0,267,266,1,0,0,0,268,276,1,0,0,0,269,272,
        5,2,0,0,270,273,3,54,27,0,271,273,3,14,7,0,272,270,1,0,0,0,272,271,
        1,0,0,0,273,275,1,0,0,0,274,269,1,0,0,0,275,278,1,0,0,0,276,274,
        1,0,0,0,276,277,1,0,0,0,277,280,1,0,0,0,278,276,1,0,0,0,279,261,
        1,0,0,0,279,267,1,0,0,0,280,281,1,0,0,0,281,282,5,58,0,0,282,31,
        1,0,0,0,283,287,5,57,0,0,284,286,3,36,18,0,285,284,1,0,0,0,286,289,
        1,0,0,0,287,285,1,0,0,0,287,288,1,0,0,0,288,290,1,0,0,0,289,287,
        1,0,0,0,290,292,5,58,0,0,291,293,5,59,0,0,292,291,1,0,0,0,292,293,
        1,0,0,0,293,33,1,0,0,0,294,295,5,17,0,0,295,35,1,0,0,0,296,305,3,
        2,1,0,297,305,3,38,19,0,298,305,3,42,21,0,299,305,3,44,22,0,300,
        305,3,46,23,0,301,305,3,48,24,0,302,305,3,50,25,0,303,305,3,52,26,
        0,304,296,1,0,0,0,304,297,1,0,0,0,304,298,1,0,0,0,304,299,1,0,0,
        0,304,300,1,0,0,0,304,301,1,0,0,0,304,302,1,0,0,0,304,303,1,0,0,
        0,305,37,1,0,0,0,306,307,3,40,20,0,307,308,7,2,0,0,308,310,3,54,
        27,0,309,311,5,59,0,0,310,309,1,0,0,0,310,311,1,0,0,0,311,39,1,0,
        0,0,312,318,5,50,0,0,313,318,3,54,27,0,314,315,5,50,0,0,315,316,
        5,24,0,0,316,318,5,50,0,0,317,312,1,0,0,0,317,313,1,0,0,0,317,314,
        1,0,0,0,318,41,1,0,0,0,319,320,5,25,0,0,320,321,3,54,27,0,321,324,
        3,32,16,0,322,323,5,26,0,0,323,325,3,32,16,0,324,322,1,0,0,0,324,
        325,1,0,0,0,325,43,1,0,0,0,326,345,5,27,0,0,327,328,3,38,19,0,328,
        329,5,59,0,0,329,330,3,54,27,0,330,331,5,59,0,0,331,332,3,38,19,
        0,332,346,1,0,0,0,333,346,3,54,27,0,334,337,5,50,0,0,335,337,3,34,
        17,0,336,334,1,0,0,0,336,335,1,0,0,0,337,340,1,0,0,0,338,341,5,50,
        0,0,339,341,3,34,17,0,340,338,1,0,0,0,340,339,1,0,0,0,341,342,1,
        0,0,0,342,343,5,18,0,0,343,344,5,28,0,0,344,346,5,50,0,0,345,327,
        1,0,0,0,345,333,1,0,0,0,345,336,1,0,0,0,346,347,1,0,0,0,347,348,
        3,32,16,0,348,45,1,0,0,0,349,350,5,44,0,0,350,351,5,59,0,0,351,47,
        1,0,0,0,352,353,5,45,0,0,353,354,5,59,0,0,354,49,1,0,0,0,355,357,
        5,43,0,0,356,358,3,54,27,0,357,356,1,0,0,0,357,358,1,0,0,0,358,359,
        1,0,0,0,359,360,5,59,0,0,360,51,1,0,0,0,361,364,5,50,0,0,362,363,
        5,24,0,0,363,365,5,50,0,0,364,362,1,0,0,0,364,365,1,0,0,0,365,366,
        1,0,0,0,366,368,5,9,0,0,367,369,3,56,28,0,368,367,1,0,0,0,368,369,
        1,0,0,0,369,370,1,0,0,0,370,372,5,10,0,0,371,373,7,0,0,0,372,371,
        1,0,0,0,372,373,1,0,0,0,373,53,1,0,0,0,374,375,6,27,-1,0,375,376,
        5,42,0,0,376,410,3,54,27,13,377,378,5,9,0,0,378,379,3,54,27,0,379,
        380,5,10,0,0,380,410,1,0,0,0,381,410,5,50,0,0,382,383,5,50,0,0,383,
        385,5,9,0,0,384,386,3,56,28,0,385,384,1,0,0,0,385,386,1,0,0,0,386,
        387,1,0,0,0,387,410,5,10,0,0,388,390,5,50,0,0,389,388,1,0,0,0,389,
        390,1,0,0,0,390,391,1,0,0,0,391,410,3,28,14,0,392,393,5,50,0,0,393,
        394,5,24,0,0,394,400,5,50,0,0,395,397,5,9,0,0,396,398,3,56,28,0,
        397,396,1,0,0,0,397,398,1,0,0,0,398,399,1,0,0,0,399,401,5,10,0,0,
        400,395,1,0,0,0,400,401,1,0,0,0,401,410,1,0,0,0,402,410,5,52,0,0,
        403,410,5,53,0,0,404,410,5,54,0,0,405,410,5,49,0,0,406,410,5,48,
        0,0,407,410,5,46,0,0,408,410,3,14,7,0,409,374,1,0,0,0,409,377,1,
        0,0,0,409,381,1,0,0,0,409,382,1,0,0,0,409,389,1,0,0,0,409,392,1,
        0,0,0,409,402,1,0,0,0,409,403,1,0,0,0,409,404,1,0,0,0,409,405,1,
        0,0,0,409,406,1,0,0,0,409,407,1,0,0,0,409,408,1,0,0,0,410,425,1,
        0,0,0,411,412,10,17,0,0,412,413,7,3,0,0,413,424,3,54,27,18,414,415,
        10,16,0,0,415,416,7,4,0,0,416,424,3,54,27,17,417,418,10,15,0,0,418,
        419,7,5,0,0,419,424,3,54,27,16,420,421,10,14,0,0,421,422,7,6,0,0,
        422,424,3,54,27,15,423,411,1,0,0,0,423,414,1,0,0,0,423,417,1,0,0,
        0,423,420,1,0,0,0,424,427,1,0,0,0,425,423,1,0,0,0,425,426,1,0,0,
        0,426,55,1,0,0,0,427,425,1,0,0,0,428,433,3,54,27,0,429,430,5,2,0,
        0,430,432,3,54,27,0,431,429,1,0,0,0,432,435,1,0,0,0,433,431,1,0,
        0,0,433,434,1,0,0,0,434,57,1,0,0,0,435,433,1,0,0,0,52,61,69,76,87,
        91,99,103,110,124,135,143,155,160,172,183,187,192,203,208,212,221,
        229,240,247,250,253,261,267,272,276,279,287,292,304,310,317,324,
        336,340,345,357,364,368,372,385,389,397,400,409,423,425,433
    ]

class MiniGoParser ( Parser ):

    grammarFileName = "MiniGo.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'var'", "','", "'='", "'const'", "'type'", 
                     "':'", "'struct'", "'interface'", "'('", "')'", "'func'", 
                     "'int'", "'float'", "'string'", "'['", "']'", "'_'", 
                     "':='", "'+='", "'-='", "'*='", "'/='", "'%='", "'.'", 
                     "'if'", "'else'", "'for'", "'range'", "'*'", "'/'", 
                     "'%'", "'+'", "'-'", "'=='", "'!='", "'<'", "'<='", 
                     "'>'", "'>='", "'&&'", "'||'", "'!'", "'return'", "'break'", 
                     "'continue'", "'nil'", "'boolean'", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'{'", "'}'", 
                     "';'", "<INVALID>", "<INVALID>", "<INVALID>", "'\\n'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "RETURN", "BREAK", 
                      "CONTINUE", "NIL", "BOOLEAN", "BOOLLIT", "KEYWORD", 
                      "ID", "OPERATOR", "INTLIT", "FLOATLIT", "STRINGLIT", 
                      "UNCLOSE_STRING", "ILLEGAL_ESCAPE", "LBRACE", "RBRACE", 
                      "SEMI", "SEPARATOR", "WS", "COMMENT", "NEWLINE", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_decl = 1
    RULE_vardecl = 2
    RULE_constdecl = 3
    RULE_typedef = 4
    RULE_funcVar = 5
    RULE_arrayVar = 6
    RULE_objdecl = 7
    RULE_structdecl = 8
    RULE_interfacedecl = 9
    RULE_funcdecl = 10
    RULE_paramlist = 11
    RULE_param = 12
    RULE_datatype = 13
    RULE_arraytype = 14
    RULE_multidimarray = 15
    RULE_block = 16
    RULE_blank_id = 17
    RULE_stmt = 18
    RULE_assignstmt = 19
    RULE_lval = 20
    RULE_ifstmt = 21
    RULE_forstmt = 22
    RULE_breakstmt = 23
    RULE_continuestmt = 24
    RULE_returnstmt = 25
    RULE_callstmt = 26
    RULE_expr = 27
    RULE_arglist = 28

    ruleNames =  [ "program", "decl", "vardecl", "constdecl", "typedef", 
                   "funcVar", "arrayVar", "objdecl", "structdecl", "interfacedecl", 
                   "funcdecl", "paramlist", "param", "datatype", "arraytype", 
                   "multidimarray", "block", "blank_id", "stmt", "assignstmt", 
                   "lval", "ifstmt", "forstmt", "breakstmt", "continuestmt", 
                   "returnstmt", "callstmt", "expr", "arglist" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    T__25=26
    T__26=27
    T__27=28
    T__28=29
    T__29=30
    T__30=31
    T__31=32
    T__32=33
    T__33=34
    T__34=35
    T__35=36
    T__36=37
    T__37=38
    T__38=39
    T__39=40
    T__40=41
    T__41=42
    RETURN=43
    BREAK=44
    CONTINUE=45
    NIL=46
    BOOLEAN=47
    BOOLLIT=48
    KEYWORD=49
    ID=50
    OPERATOR=51
    INTLIT=52
    FLOATLIT=53
    STRINGLIT=54
    UNCLOSE_STRING=55
    ILLEGAL_ESCAPE=56
    LBRACE=57
    RBRACE=58
    SEMI=59
    SEPARATOR=60
    WS=61
    COMMENT=62
    NEWLINE=63
    ERROR_CHAR=64

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(MiniGoParser.EOF, 0)

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.StmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.StmtContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_program




    def program(self):

        localctx = MiniGoParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 59 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 58
                self.stmt()
                self.state = 61 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 33631861838219826) != 0)):
                    break

            self.state = 63
            self.match(MiniGoParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def vardecl(self):
            return self.getTypedRuleContext(MiniGoParser.VardeclContext,0)


        def constdecl(self):
            return self.getTypedRuleContext(MiniGoParser.ConstdeclContext,0)


        def typedef(self):
            return self.getTypedRuleContext(MiniGoParser.TypedefContext,0)


        def funcdecl(self):
            return self.getTypedRuleContext(MiniGoParser.FuncdeclContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_decl




    def decl(self):

        localctx = MiniGoParser.DeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_decl)
        try:
            self.state = 69
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 65
                self.vardecl()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 2)
                self.state = 66
                self.constdecl()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 67
                self.typedef()
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 4)
                self.state = 68
                self.funcdecl()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VardeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def objdecl(self):
            return self.getTypedRuleContext(MiniGoParser.ObjdeclContext,0)


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_vardecl




    def vardecl(self):

        localctx = MiniGoParser.VardeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_vardecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 71
            self.match(MiniGoParser.T__0)
            self.state = 76
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 72
                    self.match(MiniGoParser.ID)
                    self.state = 73
                    self.match(MiniGoParser.T__1) 
                self.state = 78
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

            self.state = 79
            self.match(MiniGoParser.ID)
            self.state = 110
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                self.state = 103
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [12, 13, 14, 15, 47, 50]:
                    self.state = 80
                    self.datatype()
                    self.state = 91
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==3:
                        self.state = 81
                        self.match(MiniGoParser.T__2)
                        self.state = 87
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,3,self._ctx)
                        while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                            if _alt==1:
                                self.state = 82
                                self.expr(0)
                                self.state = 83
                                self.match(MiniGoParser.T__1) 
                            self.state = 89
                            self._errHandler.sync(self)
                            _alt = self._interp.adaptivePredict(self._input,3,self._ctx)

                        self.state = 90
                        self.expr(0)


                    pass
                elif token in [3]:
                    self.state = 93
                    self.match(MiniGoParser.T__2)
                    self.state = 99
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,5,self._ctx)
                    while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                        if _alt==1:
                            self.state = 94
                            self.expr(0)
                            self.state = 95
                            self.match(MiniGoParser.T__1) 
                        self.state = 101
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,5,self._ctx)

                    self.state = 102
                    self.expr(0)
                    pass
                else:
                    raise NoViableAltException(self)

                pass

            elif la_ == 2:
                self.state = 105
                self.match(MiniGoParser.T__2)
                self.state = 106
                self.arraytype()
                pass

            elif la_ == 3:
                self.state = 107
                self.match(MiniGoParser.ID)
                self.state = 108
                self.match(MiniGoParser.T__2)
                self.state = 109
                self.objdecl()
                pass


            self.state = 112
            _la = self._input.LA(1)
            if not(_la==59 or _la==63):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConstdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_constdecl




    def constdecl(self):

        localctx = MiniGoParser.ConstdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_constdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 114
            self.match(MiniGoParser.T__3)
            self.state = 115
            self.match(MiniGoParser.ID)
            self.state = 116
            self.match(MiniGoParser.T__2)
            self.state = 117
            self.expr(0)
            self.state = 118
            _la = self._input.LA(1)
            if not(_la==59 or _la==63):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypedefContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def structdecl(self):
            return self.getTypedRuleContext(MiniGoParser.StructdeclContext,0)


        def interfacedecl(self):
            return self.getTypedRuleContext(MiniGoParser.InterfacedeclContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_typedef




    def typedef(self):

        localctx = MiniGoParser.TypedefContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_typedef)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 120
            self.match(MiniGoParser.T__4)
            self.state = 121
            self.match(MiniGoParser.ID)
            self.state = 124
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7]:
                self.state = 122
                self.structdecl()
                pass
            elif token in [8]:
                self.state = 123
                self.interfacedecl()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncVarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def INTLIT(self):
            return self.getToken(MiniGoParser.INTLIT, 0)

        def FLOATLIT(self):
            return self.getToken(MiniGoParser.FLOATLIT, 0)

        def STRINGLIT(self):
            return self.getToken(MiniGoParser.STRINGLIT, 0)

        def BOOLLIT(self):
            return self.getToken(MiniGoParser.BOOLLIT, 0)

        def NIL(self):
            return self.getToken(MiniGoParser.NIL, 0)

        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def arrayVar(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayVarContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcVar




    def funcVar(self):

        localctx = MiniGoParser.FuncVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_funcVar)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 126
            self.match(MiniGoParser.ID)
            self.state = 127
            self.match(MiniGoParser.T__5)
            self.state = 135
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [52]:
                self.state = 128
                self.match(MiniGoParser.INTLIT)
                pass
            elif token in [53]:
                self.state = 129
                self.match(MiniGoParser.FLOATLIT)
                pass
            elif token in [54]:
                self.state = 130
                self.match(MiniGoParser.STRINGLIT)
                pass
            elif token in [48]:
                self.state = 131
                self.match(MiniGoParser.BOOLLIT)
                pass
            elif token in [46]:
                self.state = 132
                self.match(MiniGoParser.NIL)
                pass
            elif token in [15]:
                self.state = 133
                self.arraytype()
                pass
            elif token in [57]:
                self.state = 134
                self.arrayVar()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayVarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayVar




    def arrayVar(self):

        localctx = MiniGoParser.ArrayVarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_arrayVar)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 137
            self.match(MiniGoParser.LBRACE)
            self.state = 138
            self.expr(0)
            self.state = 143
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 139
                self.match(MiniGoParser.T__1)
                self.state = 140
                self.expr(0)
                self.state = 145
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 146
            self.match(MiniGoParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ObjdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def funcVar(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.FuncVarContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.FuncVarContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_objdecl




    def objdecl(self):

        localctx = MiniGoParser.ObjdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_objdecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 148
            self.match(MiniGoParser.ID)
            self.state = 149
            self.match(MiniGoParser.LBRACE)
            self.state = 160
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [50]:
                self.state = 155
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,11,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 150
                        self.funcVar()
                        self.state = 151
                        self.match(MiniGoParser.T__1) 
                    self.state = 157
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,11,self._ctx)

                self.state = 158
                self.funcVar()
                pass
            elif token in [58]:
                pass
            else:
                raise NoViableAltException(self)

            self.state = 162
            self.match(MiniGoParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StructdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

        def NEWLINE(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.NEWLINE)
            else:
                return self.getToken(MiniGoParser.NEWLINE, i)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def datatype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DatatypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DatatypeContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_structdecl




    def structdecl(self):

        localctx = MiniGoParser.StructdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_structdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 164
            self.match(MiniGoParser.T__6)
            self.state = 165
            self.match(MiniGoParser.LBRACE)
            self.state = 172
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==50:
                self.state = 166
                self.match(MiniGoParser.ID)
                self.state = 167
                self.datatype()
                self.state = 168
                _la = self._input.LA(1)
                if not(_la==59 or _la==63):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 174
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 175
            self.match(MiniGoParser.RBRACE)
            self.state = 176
            _la = self._input.LA(1)
            if not(_la==59 or _la==63):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InterfacedeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

        def NEWLINE(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.NEWLINE)
            else:
                return self.getToken(MiniGoParser.NEWLINE, i)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def paramlist(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ParamlistContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ParamlistContext,i)


        def datatype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DatatypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DatatypeContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_interfacedecl




    def interfacedecl(self):

        localctx = MiniGoParser.InterfacedeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_interfacedecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 178
            self.match(MiniGoParser.T__7)
            self.state = 179
            self.match(MiniGoParser.LBRACE)
            self.state = 192
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==50:
                self.state = 180
                self.match(MiniGoParser.ID)
                self.state = 181
                self.match(MiniGoParser.T__8)
                self.state = 183
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==50:
                    self.state = 182
                    self.paramlist()


                self.state = 185
                self.match(MiniGoParser.T__9)
                self.state = 187
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1266637395259392) != 0):
                    self.state = 186
                    self.datatype()


                self.state = 189
                _la = self._input.LA(1)
                if not(_la==59 or _la==63):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 194
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 195
            self.match(MiniGoParser.RBRACE)
            self.state = 196
            _la = self._input.LA(1)
            if not(_la==59 or _la==63):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def paramlist(self):
            return self.getTypedRuleContext(MiniGoParser.ParamlistContext,0)


        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcdecl




    def funcdecl(self):

        localctx = MiniGoParser.FuncdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_funcdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 198
            self.match(MiniGoParser.T__10)
            self.state = 203
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==9:
                self.state = 199
                self.match(MiniGoParser.T__8)
                self.state = 200
                self.match(MiniGoParser.ID)
                self.state = 201
                self.match(MiniGoParser.ID)
                self.state = 202
                self.match(MiniGoParser.T__9)


            self.state = 205
            self.match(MiniGoParser.ID)
            self.state = 206
            self.match(MiniGoParser.T__8)
            self.state = 208
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==50:
                self.state = 207
                self.paramlist()


            self.state = 210
            self.match(MiniGoParser.T__9)
            self.state = 212
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1266637395259392) != 0):
                self.state = 211
                self.datatype()


            self.state = 214
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamlistContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def param(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ParamContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ParamContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_paramlist




    def paramlist(self):

        localctx = MiniGoParser.ParamlistContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_paramlist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 216
            self.param()
            self.state = 221
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 217
                self.match(MiniGoParser.T__1)
                self.state = 218
                self.param()
                self.state = 223
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_param




    def param(self):

        localctx = MiniGoParser.ParamContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_param)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 224
            self.match(MiniGoParser.ID)
            self.state = 229
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 225
                self.match(MiniGoParser.T__1)
                self.state = 226
                self.match(MiniGoParser.ID)
                self.state = 231
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 232
            self.datatype()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DatatypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BOOLEAN(self):
            return self.getToken(MiniGoParser.BOOLEAN, 0)

        def ID(self):
            return self.getToken(MiniGoParser.ID, 0)

        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_datatype




    def datatype(self):

        localctx = MiniGoParser.DatatypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_datatype)
        try:
            self.state = 240
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [12]:
                self.enterOuterAlt(localctx, 1)
                self.state = 234
                self.match(MiniGoParser.T__11)
                pass
            elif token in [13]:
                self.enterOuterAlt(localctx, 2)
                self.state = 235
                self.match(MiniGoParser.T__12)
                pass
            elif token in [47]:
                self.enterOuterAlt(localctx, 3)
                self.state = 236
                self.match(MiniGoParser.BOOLEAN)
                pass
            elif token in [14]:
                self.enterOuterAlt(localctx, 4)
                self.state = 237
                self.match(MiniGoParser.T__13)
                pass
            elif token in [50]:
                self.enterOuterAlt(localctx, 5)
                self.state = 238
                self.match(MiniGoParser.ID)
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 6)
                self.state = 239
                self.arraytype()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArraytypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def datatype(self):
            return self.getTypedRuleContext(MiniGoParser.DatatypeContext,0)


        def multidimarray(self):
            return self.getTypedRuleContext(MiniGoParser.MultidimarrayContext,0)


        def INTLIT(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.INTLIT)
            else:
                return self.getToken(MiniGoParser.INTLIT, i)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def getRuleIndex(self):
            return MiniGoParser.RULE_arraytype




    def arraytype(self):

        localctx = MiniGoParser.ArraytypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_arraytype)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 245 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 242
                    self.match(MiniGoParser.T__14)
                    self.state = 243
                    _la = self._input.LA(1)
                    if not(_la==50 or _la==52):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 244
                    self.match(MiniGoParser.T__15)

                else:
                    raise NoViableAltException(self)
                self.state = 247 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,23,self._ctx)

            self.state = 250
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
            if la_ == 1:
                self.state = 249
                self.datatype()


            self.state = 253
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,25,self._ctx)
            if la_ == 1:
                self.state = 252
                self.multidimarray()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MultidimarrayContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def multidimarray(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.MultidimarrayContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.MultidimarrayContext,i)


        def objdecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ObjdeclContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ObjdeclContext,i)


        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_multidimarray




    def multidimarray(self):

        localctx = MiniGoParser.MultidimarrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_multidimarray)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 255
            self.match(MiniGoParser.LBRACE)
            self.state = 279
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [57]:
                self.state = 261
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,26,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 256
                        self.multidimarray()
                        self.state = 257
                        self.match(MiniGoParser.T__1) 
                    self.state = 263
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,26,self._ctx)

                self.state = 264
                self.multidimarray()
                pass
            elif token in [9, 15, 42, 46, 48, 49, 50, 52, 53, 54]:
                self.state = 267
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,27,self._ctx)
                if la_ == 1:
                    self.state = 265
                    self.objdecl()
                    pass

                elif la_ == 2:
                    self.state = 266
                    self.expr(0)
                    pass


                self.state = 276
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==2:
                    self.state = 269
                    self.match(MiniGoParser.T__1)
                    self.state = 272
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,28,self._ctx)
                    if la_ == 1:
                        self.state = 270
                        self.expr(0)
                        pass

                    elif la_ == 2:
                        self.state = 271
                        self.objdecl()
                        pass


                    self.state = 278
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

            self.state = 281
            self.match(MiniGoParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.StmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.StmtContext,i)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_block




    def block(self):

        localctx = MiniGoParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 283
            self.match(MiniGoParser.LBRACE)
            self.state = 287
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 33631861838219826) != 0):
                self.state = 284
                self.stmt()
                self.state = 289
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 290
            self.match(MiniGoParser.RBRACE)
            self.state = 292
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==59:
                self.state = 291
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Blank_idContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MiniGoParser.RULE_blank_id




    def blank_id(self):

        localctx = MiniGoParser.Blank_idContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_blank_id)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 294
            self.match(MiniGoParser.T__16)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def decl(self):
            return self.getTypedRuleContext(MiniGoParser.DeclContext,0)


        def assignstmt(self):
            return self.getTypedRuleContext(MiniGoParser.AssignstmtContext,0)


        def ifstmt(self):
            return self.getTypedRuleContext(MiniGoParser.IfstmtContext,0)


        def forstmt(self):
            return self.getTypedRuleContext(MiniGoParser.ForstmtContext,0)


        def breakstmt(self):
            return self.getTypedRuleContext(MiniGoParser.BreakstmtContext,0)


        def continuestmt(self):
            return self.getTypedRuleContext(MiniGoParser.ContinuestmtContext,0)


        def returnstmt(self):
            return self.getTypedRuleContext(MiniGoParser.ReturnstmtContext,0)


        def callstmt(self):
            return self.getTypedRuleContext(MiniGoParser.CallstmtContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_stmt




    def stmt(self):

        localctx = MiniGoParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_stmt)
        try:
            self.state = 304
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,33,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 296
                self.decl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 297
                self.assignstmt()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 298
                self.ifstmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 299
                self.forstmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 300
                self.breakstmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 301
                self.continuestmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 302
                self.returnstmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 303
                self.callstmt()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def lval(self):
            return self.getTypedRuleContext(MiniGoParser.LvalContext,0)


        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_assignstmt




    def assignstmt(self):

        localctx = MiniGoParser.AssignstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_assignstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 306
            self.lval()
            self.state = 307
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 16515072) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 308
            self.expr(0)
            self.state = 310
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,34,self._ctx)
            if la_ == 1:
                self.state = 309
                self.match(MiniGoParser.SEMI)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LvalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_lval




    def lval(self):

        localctx = MiniGoParser.LvalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_lval)
        try:
            self.state = 317
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 312
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 313
                self.expr(0)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 314
                self.match(MiniGoParser.ID)
                self.state = 315
                self.match(MiniGoParser.T__23)
                self.state = 316
                self.match(MiniGoParser.ID)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def block(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.BlockContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.BlockContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_ifstmt




    def ifstmt(self):

        localctx = MiniGoParser.IfstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_ifstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 319
            self.match(MiniGoParser.T__24)
            self.state = 320
            self.expr(0)
            self.state = 321
            self.block()
            self.state = 324
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==26:
                self.state = 322
                self.match(MiniGoParser.T__25)
                self.state = 323
                self.block()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def assignstmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.AssignstmtContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.AssignstmtContext,i)


        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def blank_id(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.Blank_idContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.Blank_idContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_forstmt




    def forstmt(self):

        localctx = MiniGoParser.ForstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_forstmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 326
            self.match(MiniGoParser.T__26)
            self.state = 345
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,39,self._ctx)
            if la_ == 1:
                self.state = 327
                self.assignstmt()
                self.state = 328
                self.match(MiniGoParser.SEMI)
                self.state = 329
                self.expr(0)
                self.state = 330
                self.match(MiniGoParser.SEMI)
                self.state = 331
                self.assignstmt()
                pass

            elif la_ == 2:
                self.state = 333
                self.expr(0)
                pass

            elif la_ == 3:
                self.state = 336
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [50]:
                    self.state = 334
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [17]:
                    self.state = 335
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 340
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [50]:
                    self.state = 338
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [17]:
                    self.state = 339
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 342
                self.match(MiniGoParser.T__17)
                self.state = 343
                self.match(MiniGoParser.T__27)
                self.state = 344
                self.match(MiniGoParser.ID)
                pass


            self.state = 347
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BreakstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BREAK(self):
            return self.getToken(MiniGoParser.BREAK, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_breakstmt




    def breakstmt(self):

        localctx = MiniGoParser.BreakstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_breakstmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 349
            self.match(MiniGoParser.BREAK)
            self.state = 350
            self.match(MiniGoParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ContinuestmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONTINUE(self):
            return self.getToken(MiniGoParser.CONTINUE, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_continuestmt




    def continuestmt(self):

        localctx = MiniGoParser.ContinuestmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_continuestmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 352
            self.match(MiniGoParser.CONTINUE)
            self.state = 353
            self.match(MiniGoParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReturnstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETURN(self):
            return self.getToken(MiniGoParser.RETURN, 0)

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_returnstmt




    def returnstmt(self):

        localctx = MiniGoParser.ReturnstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_returnstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 355
            self.match(MiniGoParser.RETURN)
            self.state = 357
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 33570289019290112) != 0):
                self.state = 356
                self.expr(0)


            self.state = 359
            self.match(MiniGoParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CallstmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(MiniGoParser.NEWLINE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_callstmt




    def callstmt(self):

        localctx = MiniGoParser.CallstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_callstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 361
            self.match(MiniGoParser.ID)
            self.state = 364
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==24:
                self.state = 362
                self.match(MiniGoParser.T__23)
                self.state = 363
                self.match(MiniGoParser.ID)


            self.state = 366
            self.match(MiniGoParser.T__8)
            self.state = 368
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 33570289019290112) != 0):
                self.state = 367
                self.arglist()


            self.state = 370
            self.match(MiniGoParser.T__9)
            self.state = 372
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==59 or _la==63:
                self.state = 371
                _la = self._input.LA(1)
                if not(_la==59 or _la==63):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def INTLIT(self):
            return self.getToken(MiniGoParser.INTLIT, 0)

        def FLOATLIT(self):
            return self.getToken(MiniGoParser.FLOATLIT, 0)

        def STRINGLIT(self):
            return self.getToken(MiniGoParser.STRINGLIT, 0)

        def KEYWORD(self):
            return self.getToken(MiniGoParser.KEYWORD, 0)

        def BOOLLIT(self):
            return self.getToken(MiniGoParser.BOOLLIT, 0)

        def NIL(self):
            return self.getToken(MiniGoParser.NIL, 0)

        def objdecl(self):
            return self.getTypedRuleContext(MiniGoParser.ObjdeclContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_expr



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MiniGoParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 54
        self.enterRecursionRule(localctx, 54, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 409
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,48,self._ctx)
            if la_ == 1:
                self.state = 375
                self.match(MiniGoParser.T__41)
                self.state = 376
                self.expr(13)
                pass

            elif la_ == 2:
                self.state = 377
                self.match(MiniGoParser.T__8)
                self.state = 378
                self.expr(0)
                self.state = 379
                self.match(MiniGoParser.T__9)
                pass

            elif la_ == 3:
                self.state = 381
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 4:
                self.state = 382
                self.match(MiniGoParser.ID)
                self.state = 383
                self.match(MiniGoParser.T__8)
                self.state = 385
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 33570289019290112) != 0):
                    self.state = 384
                    self.arglist()


                self.state = 387
                self.match(MiniGoParser.T__9)
                pass

            elif la_ == 5:
                self.state = 389
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==50:
                    self.state = 388
                    self.match(MiniGoParser.ID)


                self.state = 391
                self.arraytype()
                pass

            elif la_ == 6:
                self.state = 392
                self.match(MiniGoParser.ID)
                self.state = 393
                self.match(MiniGoParser.T__23)
                self.state = 394
                self.match(MiniGoParser.ID)
                self.state = 400
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,47,self._ctx)
                if la_ == 1:
                    self.state = 395
                    self.match(MiniGoParser.T__8)
                    self.state = 397
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & 33570289019290112) != 0):
                        self.state = 396
                        self.arglist()


                    self.state = 399
                    self.match(MiniGoParser.T__9)


                pass

            elif la_ == 7:
                self.state = 402
                self.match(MiniGoParser.INTLIT)
                pass

            elif la_ == 8:
                self.state = 403
                self.match(MiniGoParser.FLOATLIT)
                pass

            elif la_ == 9:
                self.state = 404
                self.match(MiniGoParser.STRINGLIT)
                pass

            elif la_ == 10:
                self.state = 405
                self.match(MiniGoParser.KEYWORD)
                pass

            elif la_ == 11:
                self.state = 406
                self.match(MiniGoParser.BOOLLIT)
                pass

            elif la_ == 12:
                self.state = 407
                self.match(MiniGoParser.NIL)
                pass

            elif la_ == 13:
                self.state = 408
                self.objdecl()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 425
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,50,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 423
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,49,self._ctx)
                    if la_ == 1:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 411
                        if not self.precpred(self._ctx, 17):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 17)")
                        self.state = 412
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 3758096384) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 413
                        self.expr(18)
                        pass

                    elif la_ == 2:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 414
                        if not self.precpred(self._ctx, 16):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 16)")
                        self.state = 415
                        _la = self._input.LA(1)
                        if not(_la==32 or _la==33):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 416
                        self.expr(17)
                        pass

                    elif la_ == 3:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 417
                        if not self.precpred(self._ctx, 15):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 15)")
                        self.state = 418
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1082331758592) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 419
                        self.expr(16)
                        pass

                    elif la_ == 4:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 420
                        if not self.precpred(self._ctx, 14):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 14)")
                        self.state = 421
                        _la = self._input.LA(1)
                        if not(_la==40 or _la==41):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 422
                        self.expr(15)
                        pass

             
                self.state = 427
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,50,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ArglistContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.ExprContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.ExprContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arglist




    def arglist(self):

        localctx = MiniGoParser.ArglistContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_arglist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 428
            self.expr(0)
            self.state = 433
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 429
                self.match(MiniGoParser.T__1)
                self.state = 430
                self.expr(0)
                self.state = 435
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[27] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 17)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 16)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 15)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 14)
         




