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
        4,1,64,511,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,1,0,4,0,64,8,0,11,0,12,0,
        65,1,0,1,0,1,1,1,1,1,1,1,1,3,1,74,8,1,1,2,1,2,1,2,5,2,79,8,2,10,
        2,12,2,82,9,2,1,2,1,2,1,2,1,2,1,2,1,2,5,2,90,8,2,10,2,12,2,93,9,
        2,1,2,3,2,96,8,2,1,2,1,2,1,2,1,2,5,2,102,8,2,10,2,12,2,105,9,2,1,
        2,3,2,108,8,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,5,2,119,8,2,10,
        2,12,2,122,9,2,1,2,1,2,1,2,3,2,127,8,2,1,2,3,2,130,8,2,1,3,1,3,1,
        3,1,3,3,3,136,8,3,1,3,1,3,1,4,1,4,1,4,1,4,3,4,144,8,4,1,4,1,4,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,157,8,5,1,6,1,6,1,6,1,6,5,
        6,163,8,6,10,6,12,6,166,9,6,1,6,1,6,1,7,1,7,1,7,1,7,1,7,5,7,175,
        8,7,10,7,12,7,178,9,7,1,7,1,7,1,7,1,8,1,8,1,8,1,8,1,8,1,8,5,8,189,
        8,8,10,8,12,8,192,9,8,1,8,1,8,1,9,1,9,1,9,1,9,1,9,3,9,201,8,9,1,
        9,1,9,3,9,205,8,9,1,9,5,9,208,8,9,10,9,12,9,211,9,9,1,9,1,9,1,10,
        1,10,1,10,1,10,3,10,219,8,10,1,10,1,10,1,10,1,10,1,10,3,10,226,8,
        10,1,10,3,10,229,8,10,1,10,1,10,1,10,1,10,1,10,1,10,5,10,237,8,10,
        10,10,12,10,240,9,10,1,10,1,10,3,10,244,8,10,1,10,3,10,247,8,10,
        1,10,3,10,250,8,10,1,10,1,10,3,10,254,8,10,1,11,1,11,1,11,5,11,259,
        8,11,10,11,12,11,262,9,11,1,12,1,12,1,12,5,12,267,8,12,10,12,12,
        12,270,9,12,1,12,1,12,1,13,1,13,1,13,1,13,1,13,1,13,3,13,280,8,13,
        1,14,1,14,1,14,4,14,285,8,14,11,14,12,14,286,1,14,3,14,290,8,14,
        1,14,3,14,293,8,14,1,15,1,15,1,15,1,15,5,15,299,8,15,10,15,12,15,
        302,9,15,1,15,1,15,1,15,3,15,307,8,15,1,15,1,15,1,15,3,15,312,8,
        15,5,15,314,8,15,10,15,12,15,317,9,15,3,15,319,8,15,1,15,1,15,1,
        16,1,16,5,16,325,8,16,10,16,12,16,328,9,16,1,16,1,16,3,16,332,8,
        16,1,17,1,17,1,18,1,18,1,18,1,18,1,18,1,18,1,18,1,18,1,18,3,18,345,
        8,18,1,19,1,19,1,19,1,19,3,19,351,8,19,1,20,1,20,1,20,1,20,1,20,
        1,20,1,20,1,20,1,20,3,20,362,8,20,1,21,1,21,1,21,1,21,1,21,3,21,
        369,8,21,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,3,22,
        381,8,22,1,22,1,22,3,22,385,8,22,1,22,1,22,1,22,3,22,390,8,22,1,
        22,1,22,1,23,1,23,1,23,1,24,1,24,1,24,1,25,1,25,1,25,1,25,3,25,404,
        8,25,1,25,1,25,1,26,1,26,1,26,1,26,1,26,1,26,1,26,5,26,415,8,26,
        10,26,12,26,418,9,26,1,26,1,26,1,26,1,26,1,26,1,27,1,27,1,27,4,27,
        428,8,27,11,27,12,27,429,1,27,3,27,433,8,27,1,28,1,28,1,28,3,28,
        438,8,28,1,28,1,28,3,28,442,8,28,1,28,1,28,1,28,1,29,1,29,1,29,1,
        29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,3,29,458,8,29,1,29,1,29,1,
        29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,3,29,471,8,29,1,29,3,
        29,474,8,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,3,29,484,8,29,
        1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,1,29,5,29,
        498,8,29,10,29,12,29,501,9,29,1,30,1,30,1,30,5,30,506,8,30,10,30,
        12,30,509,9,30,1,30,0,1,58,31,0,2,4,6,8,10,12,14,16,18,20,22,24,
        26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,0,6,2,0,50,
        50,52,52,1,0,19,24,1,0,30,32,1,0,33,34,1,0,35,40,1,0,41,42,576,0,
        63,1,0,0,0,2,73,1,0,0,0,4,75,1,0,0,0,6,131,1,0,0,0,8,139,1,0,0,0,
        10,147,1,0,0,0,12,158,1,0,0,0,14,169,1,0,0,0,16,182,1,0,0,0,18,195,
        1,0,0,0,20,214,1,0,0,0,22,255,1,0,0,0,24,263,1,0,0,0,26,279,1,0,
        0,0,28,284,1,0,0,0,30,294,1,0,0,0,32,322,1,0,0,0,34,333,1,0,0,0,
        36,344,1,0,0,0,38,346,1,0,0,0,40,361,1,0,0,0,42,363,1,0,0,0,44,370,
        1,0,0,0,46,393,1,0,0,0,48,396,1,0,0,0,50,399,1,0,0,0,52,407,1,0,
        0,0,54,427,1,0,0,0,56,434,1,0,0,0,58,483,1,0,0,0,60,502,1,0,0,0,
        62,64,3,2,1,0,63,62,1,0,0,0,64,65,1,0,0,0,65,63,1,0,0,0,65,66,1,
        0,0,0,66,67,1,0,0,0,67,68,5,0,0,1,68,1,1,0,0,0,69,74,3,4,2,0,70,
        74,3,6,3,0,71,74,3,8,4,0,72,74,3,20,10,0,73,69,1,0,0,0,73,70,1,0,
        0,0,73,71,1,0,0,0,73,72,1,0,0,0,74,3,1,0,0,0,75,80,5,1,0,0,76,77,
        5,50,0,0,77,79,5,2,0,0,78,76,1,0,0,0,79,82,1,0,0,0,80,78,1,0,0,0,
        80,81,1,0,0,0,81,83,1,0,0,0,82,80,1,0,0,0,83,126,5,50,0,0,84,95,
        3,26,13,0,85,91,5,3,0,0,86,87,3,58,29,0,87,88,5,2,0,0,88,90,1,0,
        0,0,89,86,1,0,0,0,90,93,1,0,0,0,91,89,1,0,0,0,91,92,1,0,0,0,92,94,
        1,0,0,0,93,91,1,0,0,0,94,96,3,58,29,0,95,85,1,0,0,0,95,96,1,0,0,
        0,96,108,1,0,0,0,97,103,5,3,0,0,98,99,3,58,29,0,99,100,5,2,0,0,100,
        102,1,0,0,0,101,98,1,0,0,0,102,105,1,0,0,0,103,101,1,0,0,0,103,104,
        1,0,0,0,104,106,1,0,0,0,105,103,1,0,0,0,106,108,3,58,29,0,107,84,
        1,0,0,0,107,97,1,0,0,0,108,127,1,0,0,0,109,110,5,3,0,0,110,127,3,
        28,14,0,111,112,5,50,0,0,112,113,5,3,0,0,113,114,5,50,0,0,114,120,
        5,57,0,0,115,116,3,10,5,0,116,117,5,2,0,0,117,119,1,0,0,0,118,115,
        1,0,0,0,119,122,1,0,0,0,120,118,1,0,0,0,120,121,1,0,0,0,121,123,
        1,0,0,0,122,120,1,0,0,0,123,124,3,10,5,0,124,125,5,58,0,0,125,127,
        1,0,0,0,126,107,1,0,0,0,126,109,1,0,0,0,126,111,1,0,0,0,127,129,
        1,0,0,0,128,130,5,60,0,0,129,128,1,0,0,0,129,130,1,0,0,0,130,5,1,
        0,0,0,131,132,5,4,0,0,132,135,5,50,0,0,133,134,5,3,0,0,134,136,3,
        58,29,0,135,133,1,0,0,0,135,136,1,0,0,0,136,137,1,0,0,0,137,138,
        5,60,0,0,138,7,1,0,0,0,139,140,5,5,0,0,140,143,5,50,0,0,141,144,
        3,16,8,0,142,144,3,18,9,0,143,141,1,0,0,0,143,142,1,0,0,0,144,145,
        1,0,0,0,145,146,5,60,0,0,146,9,1,0,0,0,147,148,5,50,0,0,148,156,
        5,6,0,0,149,157,5,52,0,0,150,157,5,53,0,0,151,157,5,55,0,0,152,157,
        5,48,0,0,153,157,5,47,0,0,154,157,3,28,14,0,155,157,3,12,6,0,156,
        149,1,0,0,0,156,150,1,0,0,0,156,151,1,0,0,0,156,152,1,0,0,0,156,
        153,1,0,0,0,156,154,1,0,0,0,156,155,1,0,0,0,157,11,1,0,0,0,158,159,
        5,57,0,0,159,164,3,58,29,0,160,161,5,2,0,0,161,163,3,58,29,0,162,
        160,1,0,0,0,163,166,1,0,0,0,164,162,1,0,0,0,164,165,1,0,0,0,165,
        167,1,0,0,0,166,164,1,0,0,0,167,168,5,58,0,0,168,13,1,0,0,0,169,
        170,5,50,0,0,170,176,5,57,0,0,171,172,3,10,5,0,172,173,5,2,0,0,173,
        175,1,0,0,0,174,171,1,0,0,0,175,178,1,0,0,0,176,174,1,0,0,0,176,
        177,1,0,0,0,177,179,1,0,0,0,178,176,1,0,0,0,179,180,3,10,5,0,180,
        181,5,58,0,0,181,15,1,0,0,0,182,183,5,7,0,0,183,190,5,57,0,0,184,
        185,5,50,0,0,185,186,3,26,13,0,186,187,5,60,0,0,187,189,1,0,0,0,
        188,184,1,0,0,0,189,192,1,0,0,0,190,188,1,0,0,0,190,191,1,0,0,0,
        191,193,1,0,0,0,192,190,1,0,0,0,193,194,5,58,0,0,194,17,1,0,0,0,
        195,196,5,8,0,0,196,209,5,57,0,0,197,198,5,50,0,0,198,200,5,9,0,
        0,199,201,3,22,11,0,200,199,1,0,0,0,200,201,1,0,0,0,201,202,1,0,
        0,0,202,204,5,10,0,0,203,205,3,26,13,0,204,203,1,0,0,0,204,205,1,
        0,0,0,205,206,1,0,0,0,206,208,5,60,0,0,207,197,1,0,0,0,208,211,1,
        0,0,0,209,207,1,0,0,0,209,210,1,0,0,0,210,212,1,0,0,0,211,209,1,
        0,0,0,212,213,5,58,0,0,213,19,1,0,0,0,214,246,5,11,0,0,215,216,5,
        50,0,0,216,218,5,9,0,0,217,219,3,22,11,0,218,217,1,0,0,0,218,219,
        1,0,0,0,219,220,1,0,0,0,220,247,5,10,0,0,221,222,5,9,0,0,222,225,
        5,50,0,0,223,226,3,26,13,0,224,226,5,50,0,0,225,223,1,0,0,0,225,
        224,1,0,0,0,226,227,1,0,0,0,227,229,5,10,0,0,228,221,1,0,0,0,228,
        229,1,0,0,0,229,230,1,0,0,0,230,231,5,50,0,0,231,243,5,9,0,0,232,
        233,5,50,0,0,233,234,3,26,13,0,234,235,5,2,0,0,235,237,1,0,0,0,236,
        232,1,0,0,0,237,240,1,0,0,0,238,236,1,0,0,0,238,239,1,0,0,0,239,
        241,1,0,0,0,240,238,1,0,0,0,241,242,5,50,0,0,242,244,3,26,13,0,243,
        238,1,0,0,0,243,244,1,0,0,0,244,245,1,0,0,0,245,247,5,10,0,0,246,
        215,1,0,0,0,246,228,1,0,0,0,247,249,1,0,0,0,248,250,3,26,13,0,249,
        248,1,0,0,0,249,250,1,0,0,0,250,251,1,0,0,0,251,253,3,32,16,0,252,
        254,5,60,0,0,253,252,1,0,0,0,253,254,1,0,0,0,254,21,1,0,0,0,255,
        260,3,24,12,0,256,257,5,2,0,0,257,259,3,24,12,0,258,256,1,0,0,0,
        259,262,1,0,0,0,260,258,1,0,0,0,260,261,1,0,0,0,261,23,1,0,0,0,262,
        260,1,0,0,0,263,268,5,50,0,0,264,265,5,2,0,0,265,267,5,50,0,0,266,
        264,1,0,0,0,267,270,1,0,0,0,268,266,1,0,0,0,268,269,1,0,0,0,269,
        271,1,0,0,0,270,268,1,0,0,0,271,272,3,26,13,0,272,25,1,0,0,0,273,
        280,5,12,0,0,274,280,5,13,0,0,275,280,5,14,0,0,276,280,5,15,0,0,
        277,280,5,50,0,0,278,280,3,28,14,0,279,273,1,0,0,0,279,274,1,0,0,
        0,279,275,1,0,0,0,279,276,1,0,0,0,279,277,1,0,0,0,279,278,1,0,0,
        0,280,27,1,0,0,0,281,282,5,16,0,0,282,283,7,0,0,0,283,285,5,17,0,
        0,284,281,1,0,0,0,285,286,1,0,0,0,286,284,1,0,0,0,286,287,1,0,0,
        0,287,289,1,0,0,0,288,290,3,26,13,0,289,288,1,0,0,0,289,290,1,0,
        0,0,290,292,1,0,0,0,291,293,3,30,15,0,292,291,1,0,0,0,292,293,1,
        0,0,0,293,29,1,0,0,0,294,318,5,57,0,0,295,296,3,30,15,0,296,297,
        5,2,0,0,297,299,1,0,0,0,298,295,1,0,0,0,299,302,1,0,0,0,300,298,
        1,0,0,0,300,301,1,0,0,0,301,303,1,0,0,0,302,300,1,0,0,0,303,319,
        3,30,15,0,304,307,3,14,7,0,305,307,3,58,29,0,306,304,1,0,0,0,306,
        305,1,0,0,0,307,315,1,0,0,0,308,311,5,2,0,0,309,312,3,58,29,0,310,
        312,3,14,7,0,311,309,1,0,0,0,311,310,1,0,0,0,312,314,1,0,0,0,313,
        308,1,0,0,0,314,317,1,0,0,0,315,313,1,0,0,0,315,316,1,0,0,0,316,
        319,1,0,0,0,317,315,1,0,0,0,318,300,1,0,0,0,318,306,1,0,0,0,319,
        320,1,0,0,0,320,321,5,58,0,0,321,31,1,0,0,0,322,326,5,57,0,0,323,
        325,3,36,18,0,324,323,1,0,0,0,325,328,1,0,0,0,326,324,1,0,0,0,326,
        327,1,0,0,0,327,329,1,0,0,0,328,326,1,0,0,0,329,331,5,58,0,0,330,
        332,5,60,0,0,331,330,1,0,0,0,331,332,1,0,0,0,332,33,1,0,0,0,333,
        334,5,18,0,0,334,35,1,0,0,0,335,345,3,4,2,0,336,345,3,6,3,0,337,
        345,3,38,19,0,338,345,3,42,21,0,339,345,3,44,22,0,340,345,3,46,23,
        0,341,345,3,48,24,0,342,345,3,50,25,0,343,345,3,56,28,0,344,335,
        1,0,0,0,344,336,1,0,0,0,344,337,1,0,0,0,344,338,1,0,0,0,344,339,
        1,0,0,0,344,340,1,0,0,0,344,341,1,0,0,0,344,342,1,0,0,0,344,343,
        1,0,0,0,345,37,1,0,0,0,346,347,3,40,20,0,347,348,7,1,0,0,348,350,
        3,58,29,0,349,351,5,60,0,0,350,349,1,0,0,0,350,351,1,0,0,0,351,39,
        1,0,0,0,352,362,5,50,0,0,353,354,5,50,0,0,354,355,5,16,0,0,355,356,
        3,58,29,0,356,357,5,17,0,0,357,362,1,0,0,0,358,359,5,50,0,0,359,
        360,5,25,0,0,360,362,5,50,0,0,361,352,1,0,0,0,361,353,1,0,0,0,361,
        358,1,0,0,0,362,41,1,0,0,0,363,364,5,26,0,0,364,365,3,58,29,0,365,
        368,3,32,16,0,366,367,5,27,0,0,367,369,3,32,16,0,368,366,1,0,0,0,
        368,369,1,0,0,0,369,43,1,0,0,0,370,389,5,28,0,0,371,372,3,38,19,
        0,372,373,5,60,0,0,373,374,3,58,29,0,374,375,5,60,0,0,375,376,3,
        38,19,0,376,390,1,0,0,0,377,390,3,58,29,0,378,381,5,50,0,0,379,381,
        3,34,17,0,380,378,1,0,0,0,380,379,1,0,0,0,381,384,1,0,0,0,382,385,
        5,50,0,0,383,385,3,34,17,0,384,382,1,0,0,0,384,383,1,0,0,0,385,386,
        1,0,0,0,386,387,5,19,0,0,387,388,5,29,0,0,388,390,5,50,0,0,389,371,
        1,0,0,0,389,377,1,0,0,0,389,380,1,0,0,0,390,391,1,0,0,0,391,392,
        3,32,16,0,392,45,1,0,0,0,393,394,5,45,0,0,394,395,5,60,0,0,395,47,
        1,0,0,0,396,397,5,46,0,0,397,398,5,60,0,0,398,49,1,0,0,0,399,403,
        5,44,0,0,400,404,3,58,29,0,401,404,3,52,26,0,402,404,3,54,27,0,403,
        400,1,0,0,0,403,401,1,0,0,0,403,402,1,0,0,0,403,404,1,0,0,0,404,
        405,1,0,0,0,405,406,5,60,0,0,406,51,1,0,0,0,407,408,5,50,0,0,408,
        416,5,57,0,0,409,410,5,50,0,0,410,411,5,6,0,0,411,412,3,58,29,0,
        412,413,5,2,0,0,413,415,1,0,0,0,414,409,1,0,0,0,415,418,1,0,0,0,
        416,414,1,0,0,0,416,417,1,0,0,0,417,419,1,0,0,0,418,416,1,0,0,0,
        419,420,5,50,0,0,420,421,5,6,0,0,421,422,3,58,29,0,422,423,5,58,
        0,0,423,53,1,0,0,0,424,425,5,16,0,0,425,426,5,52,0,0,426,428,5,17,
        0,0,427,424,1,0,0,0,428,429,1,0,0,0,429,427,1,0,0,0,429,430,1,0,
        0,0,430,432,1,0,0,0,431,433,3,30,15,0,432,431,1,0,0,0,432,433,1,
        0,0,0,433,55,1,0,0,0,434,437,5,50,0,0,435,436,5,25,0,0,436,438,5,
        50,0,0,437,435,1,0,0,0,437,438,1,0,0,0,438,439,1,0,0,0,439,441,5,
        9,0,0,440,442,3,60,30,0,441,440,1,0,0,0,441,442,1,0,0,0,442,443,
        1,0,0,0,443,444,5,10,0,0,444,445,5,60,0,0,445,57,1,0,0,0,446,447,
        6,29,-1,0,447,448,5,43,0,0,448,484,3,58,29,14,449,450,5,9,0,0,450,
        451,3,58,29,0,451,452,5,10,0,0,452,484,1,0,0,0,453,484,5,50,0,0,
        454,455,5,50,0,0,455,457,5,9,0,0,456,458,3,60,30,0,457,456,1,0,0,
        0,457,458,1,0,0,0,458,459,1,0,0,0,459,484,5,10,0,0,460,461,5,50,
        0,0,461,462,5,16,0,0,462,463,3,58,29,0,463,464,5,17,0,0,464,484,
        1,0,0,0,465,466,5,50,0,0,466,467,5,25,0,0,467,473,5,50,0,0,468,470,
        5,9,0,0,469,471,3,60,30,0,470,469,1,0,0,0,470,471,1,0,0,0,471,472,
        1,0,0,0,472,474,5,10,0,0,473,468,1,0,0,0,473,474,1,0,0,0,474,484,
        1,0,0,0,475,484,5,52,0,0,476,484,5,53,0,0,477,484,5,55,0,0,478,484,
        5,49,0,0,479,484,3,28,14,0,480,484,5,48,0,0,481,484,5,47,0,0,482,
        484,3,14,7,0,483,446,1,0,0,0,483,449,1,0,0,0,483,453,1,0,0,0,483,
        454,1,0,0,0,483,460,1,0,0,0,483,465,1,0,0,0,483,475,1,0,0,0,483,
        476,1,0,0,0,483,477,1,0,0,0,483,478,1,0,0,0,483,479,1,0,0,0,483,
        480,1,0,0,0,483,481,1,0,0,0,483,482,1,0,0,0,484,499,1,0,0,0,485,
        486,10,18,0,0,486,487,7,2,0,0,487,498,3,58,29,19,488,489,10,17,0,
        0,489,490,7,3,0,0,490,498,3,58,29,18,491,492,10,16,0,0,492,493,7,
        4,0,0,493,498,3,58,29,17,494,495,10,15,0,0,495,496,7,5,0,0,496,498,
        3,58,29,16,497,485,1,0,0,0,497,488,1,0,0,0,497,491,1,0,0,0,497,494,
        1,0,0,0,498,501,1,0,0,0,499,497,1,0,0,0,499,500,1,0,0,0,500,59,1,
        0,0,0,501,499,1,0,0,0,502,507,3,58,29,0,503,504,5,2,0,0,504,506,
        3,58,29,0,505,503,1,0,0,0,506,509,1,0,0,0,507,505,1,0,0,0,507,508,
        1,0,0,0,508,61,1,0,0,0,509,507,1,0,0,0,60,65,73,80,91,95,103,107,
        120,126,129,135,143,156,164,176,190,200,204,209,218,225,228,238,
        243,246,249,253,260,268,279,286,289,292,300,306,311,315,318,326,
        331,344,350,361,368,380,384,389,403,416,429,432,437,441,457,470,
        473,483,497,499,507
    ]

class MiniGoParser ( Parser ):

    grammarFileName = "MiniGo.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'var'", "','", "'='", "'const'", "'type'", 
                     "':'", "'struct'", "'interface'", "'('", "')'", "'func'", 
                     "'int'", "'float'", "'boolean'", "'string'", "'['", 
                     "']'", "'_'", "':='", "'+='", "'-='", "'*='", "'/='", 
                     "'%='", "'.'", "'if'", "'else'", "'for'", "'range'", 
                     "'*'", "'/'", "'%'", "'+'", "'-'", "'=='", "'!='", 
                     "'<'", "'<='", "'>'", "'>='", "'&&'", "'||'", "'!'", 
                     "'return'", "'break'", "'continue'", "'nil'", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'{'", "'}'", "<INVALID>", "';'", "<INVALID>", "<INVALID>", 
                     "'\\n'" ]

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
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "RETURN", "BREAK", "CONTINUE", "NIL", "BOOLLIT", "KEYWORD", 
                      "ID", "OPERATOR", "INTLIT", "FLOATLIT", "ILLEGAL_ESCAPE", 
                      "STRINGLIT", "UNCLOSE_STRING", "LBRACE", "RBRACE", 
                      "SEPARATOR", "SEMI", "WS", "COMMENT", "NEWLINE", "ERROR_CHAR" ]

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
    RULE_objreturn = 26
    RULE_arrayreturn = 27
    RULE_callstmt = 28
    RULE_expr = 29
    RULE_arglist = 30

    ruleNames =  [ "program", "decl", "vardecl", "constdecl", "typedef", 
                   "funcVar", "arrayVar", "objdecl", "structdecl", "interfacedecl", 
                   "funcdecl", "paramlist", "param", "datatype", "arraytype", 
                   "multidimarray", "block", "blank_id", "stmt", "assignstmt", 
                   "lval", "ifstmt", "forstmt", "breakstmt", "continuestmt", 
                   "returnstmt", "objreturn", "arrayreturn", "callstmt", 
                   "expr", "arglist" ]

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
    T__42=43
    RETURN=44
    BREAK=45
    CONTINUE=46
    NIL=47
    BOOLLIT=48
    KEYWORD=49
    ID=50
    OPERATOR=51
    INTLIT=52
    FLOATLIT=53
    ILLEGAL_ESCAPE=54
    STRINGLIT=55
    UNCLOSE_STRING=56
    LBRACE=57
    RBRACE=58
    SEPARATOR=59
    SEMI=60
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

        def decl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DeclContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DeclContext,i)


        def getRuleIndex(self):
            return MiniGoParser.RULE_program




    def program(self):

        localctx = MiniGoParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 63 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 62
                self.decl()
                self.state = 65 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 2098) != 0)):
                    break

            self.state = 67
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
            self.state = 73
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 69
                self.vardecl()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 2)
                self.state = 70
                self.constdecl()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 71
                self.typedef()
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 4)
                self.state = 72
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

        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


        def LBRACE(self):
            return self.getToken(MiniGoParser.LBRACE, 0)

        def funcVar(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.FuncVarContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.FuncVarContext,i)


        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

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
            self.state = 75
            self.match(MiniGoParser.T__0)
            self.state = 80
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 76
                    self.match(MiniGoParser.ID)
                    self.state = 77
                    self.match(MiniGoParser.T__1) 
                self.state = 82
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

            self.state = 83
            self.match(MiniGoParser.ID)
            self.state = 126
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
            if la_ == 1:
                self.state = 107
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [12, 13, 14, 15, 16, 50]:
                    self.state = 84
                    self.datatype()
                    self.state = 95
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==3:
                        self.state = 85
                        self.match(MiniGoParser.T__2)
                        self.state = 91
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,3,self._ctx)
                        while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                            if _alt==1:
                                self.state = 86
                                self.expr(0)
                                self.state = 87
                                self.match(MiniGoParser.T__1) 
                            self.state = 93
                            self._errHandler.sync(self)
                            _alt = self._interp.adaptivePredict(self._input,3,self._ctx)

                        self.state = 94
                        self.expr(0)


                    pass
                elif token in [3]:
                    self.state = 97
                    self.match(MiniGoParser.T__2)
                    self.state = 103
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,5,self._ctx)
                    while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                        if _alt==1:
                            self.state = 98
                            self.expr(0)
                            self.state = 99
                            self.match(MiniGoParser.T__1) 
                        self.state = 105
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,5,self._ctx)

                    self.state = 106
                    self.expr(0)
                    pass
                else:
                    raise NoViableAltException(self)

                pass

            elif la_ == 2:
                self.state = 109
                self.match(MiniGoParser.T__2)
                self.state = 110
                self.arraytype()
                pass

            elif la_ == 3:
                self.state = 111
                self.match(MiniGoParser.ID)
                self.state = 112
                self.match(MiniGoParser.T__2)
                self.state = 113
                self.match(MiniGoParser.ID)
                self.state = 114
                self.match(MiniGoParser.LBRACE)
                self.state = 120
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,7,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 115
                        self.funcVar()
                        self.state = 116
                        self.match(MiniGoParser.T__1) 
                    self.state = 122
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,7,self._ctx)

                self.state = 123
                self.funcVar()
                self.state = 124
                self.match(MiniGoParser.RBRACE)
                pass


            self.state = 129
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 128
                self.match(MiniGoParser.SEMI)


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

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def expr(self):
            return self.getTypedRuleContext(MiniGoParser.ExprContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_constdecl




    def constdecl(self):

        localctx = MiniGoParser.ConstdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_constdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 131
            self.match(MiniGoParser.T__3)
            self.state = 132
            self.match(MiniGoParser.ID)
            self.state = 135
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==3:
                self.state = 133
                self.match(MiniGoParser.T__2)
                self.state = 134
                self.expr(0)


            self.state = 137
            self.match(MiniGoParser.SEMI)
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

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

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
            self.state = 139
            self.match(MiniGoParser.T__4)
            self.state = 140
            self.match(MiniGoParser.ID)
            self.state = 143
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7]:
                self.state = 141
                self.structdecl()
                pass
            elif token in [8]:
                self.state = 142
                self.interfacedecl()
                pass
            else:
                raise NoViableAltException(self)

            self.state = 145
            self.match(MiniGoParser.SEMI)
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
            self.state = 147
            self.match(MiniGoParser.ID)
            self.state = 148
            self.match(MiniGoParser.T__5)
            self.state = 156
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [52]:
                self.state = 149
                self.match(MiniGoParser.INTLIT)
                pass
            elif token in [53]:
                self.state = 150
                self.match(MiniGoParser.FLOATLIT)
                pass
            elif token in [55]:
                self.state = 151
                self.match(MiniGoParser.STRINGLIT)
                pass
            elif token in [48]:
                self.state = 152
                self.match(MiniGoParser.BOOLLIT)
                pass
            elif token in [47]:
                self.state = 153
                self.match(MiniGoParser.NIL)
                pass
            elif token in [16]:
                self.state = 154
                self.arraytype()
                pass
            elif token in [57]:
                self.state = 155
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
            self.state = 158
            self.match(MiniGoParser.LBRACE)
            self.state = 159
            self.expr(0)
            self.state = 164
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 160
                self.match(MiniGoParser.T__1)
                self.state = 161
                self.expr(0)
                self.state = 166
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 167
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

        def funcVar(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.FuncVarContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.FuncVarContext,i)


        def RBRACE(self):
            return self.getToken(MiniGoParser.RBRACE, 0)

        def getRuleIndex(self):
            return MiniGoParser.RULE_objdecl




    def objdecl(self):

        localctx = MiniGoParser.ObjdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_objdecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 169
            self.match(MiniGoParser.ID)
            self.state = 170
            self.match(MiniGoParser.LBRACE)
            self.state = 176
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,14,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 171
                    self.funcVar()
                    self.state = 172
                    self.match(MiniGoParser.T__1) 
                self.state = 178
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,14,self._ctx)

            self.state = 179
            self.funcVar()
            self.state = 180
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


        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

        def getRuleIndex(self):
            return MiniGoParser.RULE_structdecl




    def structdecl(self):

        localctx = MiniGoParser.StructdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_structdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 182
            self.match(MiniGoParser.T__6)
            self.state = 183
            self.match(MiniGoParser.LBRACE)
            self.state = 190
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==50:
                self.state = 184
                self.match(MiniGoParser.ID)
                self.state = 185
                self.datatype()
                self.state = 186
                self.match(MiniGoParser.SEMI)
                self.state = 192
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 193
            self.match(MiniGoParser.RBRACE)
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

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def SEMI(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.SEMI)
            else:
                return self.getToken(MiniGoParser.SEMI, i)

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
            self.state = 195
            self.match(MiniGoParser.T__7)
            self.state = 196
            self.match(MiniGoParser.LBRACE)
            self.state = 209
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==50:
                self.state = 197
                self.match(MiniGoParser.ID)
                self.state = 198
                self.match(MiniGoParser.T__8)
                self.state = 200
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==50:
                    self.state = 199
                    self.paramlist()


                self.state = 202
                self.match(MiniGoParser.T__9)
                self.state = 204
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1125899906969600) != 0):
                    self.state = 203
                    self.datatype()


                self.state = 206
                self.match(MiniGoParser.SEMI)
                self.state = 211
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 212
            self.match(MiniGoParser.RBRACE)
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

        def block(self):
            return self.getTypedRuleContext(MiniGoParser.BlockContext,0)


        def datatype(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MiniGoParser.DatatypeContext)
            else:
                return self.getTypedRuleContext(MiniGoParser.DatatypeContext,i)


        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

        def paramlist(self):
            return self.getTypedRuleContext(MiniGoParser.ParamlistContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_funcdecl




    def funcdecl(self):

        localctx = MiniGoParser.FuncdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_funcdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 214
            self.match(MiniGoParser.T__10)
            self.state = 246
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
            if la_ == 1:
                self.state = 215
                self.match(MiniGoParser.ID)
                self.state = 216
                self.match(MiniGoParser.T__8)
                self.state = 218
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==50:
                    self.state = 217
                    self.paramlist()


                self.state = 220
                self.match(MiniGoParser.T__9)
                pass

            elif la_ == 2:
                self.state = 228
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==9:
                    self.state = 221
                    self.match(MiniGoParser.T__8)
                    self.state = 222
                    self.match(MiniGoParser.ID)
                    self.state = 225
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,20,self._ctx)
                    if la_ == 1:
                        self.state = 223
                        self.datatype()
                        pass

                    elif la_ == 2:
                        self.state = 224
                        self.match(MiniGoParser.ID)
                        pass


                    self.state = 227
                    self.match(MiniGoParser.T__9)


                self.state = 230
                self.match(MiniGoParser.ID)
                self.state = 231
                self.match(MiniGoParser.T__8)
                self.state = 243
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==50:
                    self.state = 238
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,22,self._ctx)
                    while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                        if _alt==1:
                            self.state = 232
                            self.match(MiniGoParser.ID)
                            self.state = 233
                            self.datatype()
                            self.state = 234
                            self.match(MiniGoParser.T__1) 
                        self.state = 240
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,22,self._ctx)

                    self.state = 241
                    self.match(MiniGoParser.ID)
                    self.state = 242
                    self.datatype()


                self.state = 245
                self.match(MiniGoParser.T__9)
                pass


            self.state = 249
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1125899906969600) != 0):
                self.state = 248
                self.datatype()


            self.state = 251
            self.block()
            self.state = 253
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 252
                self.match(MiniGoParser.SEMI)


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
            self.state = 255
            self.param()
            self.state = 260
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 256
                self.match(MiniGoParser.T__1)
                self.state = 257
                self.param()
                self.state = 262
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
            self.state = 263
            self.match(MiniGoParser.ID)
            self.state = 268
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 264
                self.match(MiniGoParser.T__1)
                self.state = 265
                self.match(MiniGoParser.ID)
                self.state = 270
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 271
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
            self.state = 279
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [12]:
                self.enterOuterAlt(localctx, 1)
                self.state = 273
                self.match(MiniGoParser.T__11)
                pass
            elif token in [13]:
                self.enterOuterAlt(localctx, 2)
                self.state = 274
                self.match(MiniGoParser.T__12)
                pass
            elif token in [14]:
                self.enterOuterAlt(localctx, 3)
                self.state = 275
                self.match(MiniGoParser.T__13)
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 4)
                self.state = 276
                self.match(MiniGoParser.T__14)
                pass
            elif token in [50]:
                self.enterOuterAlt(localctx, 5)
                self.state = 277
                self.match(MiniGoParser.ID)
                pass
            elif token in [16]:
                self.enterOuterAlt(localctx, 6)
                self.state = 278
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
            self.state = 284 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 281
                    self.match(MiniGoParser.T__15)
                    self.state = 282
                    _la = self._input.LA(1)
                    if not(_la==50 or _la==52):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 283
                    self.match(MiniGoParser.T__16)

                else:
                    raise NoViableAltException(self)
                self.state = 286 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,30,self._ctx)

            self.state = 289
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,31,self._ctx)
            if la_ == 1:
                self.state = 288
                self.datatype()


            self.state = 292
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,32,self._ctx)
            if la_ == 1:
                self.state = 291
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
            self.state = 294
            self.match(MiniGoParser.LBRACE)
            self.state = 318
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [57]:
                self.state = 300
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,33,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 295
                        self.multidimarray()
                        self.state = 296
                        self.match(MiniGoParser.T__1) 
                    self.state = 302
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,33,self._ctx)

                self.state = 303
                self.multidimarray()
                pass
            elif token in [9, 16, 43, 47, 48, 49, 50, 52, 53, 55]:
                self.state = 306
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,34,self._ctx)
                if la_ == 1:
                    self.state = 304
                    self.objdecl()
                    pass

                elif la_ == 2:
                    self.state = 305
                    self.expr(0)
                    pass


                self.state = 315
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==2:
                    self.state = 308
                    self.match(MiniGoParser.T__1)
                    self.state = 311
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
                    if la_ == 1:
                        self.state = 309
                        self.expr(0)
                        pass

                    elif la_ == 2:
                        self.state = 310
                        self.objdecl()
                        pass


                    self.state = 317
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

            self.state = 320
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
            self.state = 322
            self.match(MiniGoParser.LBRACE)
            self.state = 326
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 1249045544697874) != 0):
                self.state = 323
                self.stmt()
                self.state = 328
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 329
            self.match(MiniGoParser.RBRACE)
            self.state = 331
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,39,self._ctx)
            if la_ == 1:
                self.state = 330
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
            self.state = 333
            self.match(MiniGoParser.T__17)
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

        def vardecl(self):
            return self.getTypedRuleContext(MiniGoParser.VardeclContext,0)


        def constdecl(self):
            return self.getTypedRuleContext(MiniGoParser.ConstdeclContext,0)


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
            self.state = 344
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,40,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 335
                self.vardecl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 336
                self.constdecl()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 337
                self.assignstmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 338
                self.ifstmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 339
                self.forstmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 340
                self.breakstmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 341
                self.continuestmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 342
                self.returnstmt()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 343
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
            self.state = 346
            self.lval()
            self.state = 347
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 33030144) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 348
            self.expr(0)
            self.state = 350
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,41,self._ctx)
            if la_ == 1:
                self.state = 349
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
            self.state = 361
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,42,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 352
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 353
                self.match(MiniGoParser.ID)
                self.state = 354
                self.match(MiniGoParser.T__15)
                self.state = 355
                self.expr(0)
                self.state = 356
                self.match(MiniGoParser.T__16)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 358
                self.match(MiniGoParser.ID)
                self.state = 359
                self.match(MiniGoParser.T__24)
                self.state = 360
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
            self.state = 363
            self.match(MiniGoParser.T__25)
            self.state = 364
            self.expr(0)
            self.state = 365
            self.block()
            self.state = 368
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==27:
                self.state = 366
                self.match(MiniGoParser.T__26)
                self.state = 367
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
            self.state = 370
            self.match(MiniGoParser.T__27)
            self.state = 389
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,46,self._ctx)
            if la_ == 1:
                self.state = 371
                self.assignstmt()
                self.state = 372
                self.match(MiniGoParser.SEMI)
                self.state = 373
                self.expr(0)
                self.state = 374
                self.match(MiniGoParser.SEMI)
                self.state = 375
                self.assignstmt()
                pass

            elif la_ == 2:
                self.state = 377
                self.expr(0)
                pass

            elif la_ == 3:
                self.state = 380
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [50]:
                    self.state = 378
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [18]:
                    self.state = 379
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 384
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [50]:
                    self.state = 382
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [18]:
                    self.state = 383
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 386
                self.match(MiniGoParser.T__18)
                self.state = 387
                self.match(MiniGoParser.T__28)
                self.state = 388
                self.match(MiniGoParser.ID)
                pass


            self.state = 391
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
            self.state = 393
            self.match(MiniGoParser.BREAK)
            self.state = 394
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
            self.state = 396
            self.match(MiniGoParser.CONTINUE)
            self.state = 397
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


        def objreturn(self):
            return self.getTypedRuleContext(MiniGoParser.ObjreturnContext,0)


        def arrayreturn(self):
            return self.getTypedRuleContext(MiniGoParser.ArrayreturnContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_returnstmt




    def returnstmt(self):

        localctx = MiniGoParser.ReturnstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_returnstmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 399
            self.match(MiniGoParser.RETURN)
            self.state = 403
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,47,self._ctx)
            if la_ == 1:
                self.state = 400
                self.expr(0)

            elif la_ == 2:
                self.state = 401
                self.objreturn()

            elif la_ == 3:
                self.state = 402
                self.arrayreturn()


            self.state = 405
            self.match(MiniGoParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ObjreturnContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.ID)
            else:
                return self.getToken(MiniGoParser.ID, i)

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
            return MiniGoParser.RULE_objreturn




    def objreturn(self):

        localctx = MiniGoParser.ObjreturnContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_objreturn)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 407
            self.match(MiniGoParser.ID)
            self.state = 408
            self.match(MiniGoParser.LBRACE)
            self.state = 416
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,48,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 409
                    self.match(MiniGoParser.ID)
                    self.state = 410
                    self.match(MiniGoParser.T__5)
                    self.state = 411
                    self.expr(0)
                    self.state = 412
                    self.match(MiniGoParser.T__1) 
                self.state = 418
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,48,self._ctx)

            self.state = 419
            self.match(MiniGoParser.ID)
            self.state = 420
            self.match(MiniGoParser.T__5)
            self.state = 421
            self.expr(0)
            self.state = 422
            self.match(MiniGoParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayreturnContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INTLIT(self, i:int=None):
            if i is None:
                return self.getTokens(MiniGoParser.INTLIT)
            else:
                return self.getToken(MiniGoParser.INTLIT, i)

        def multidimarray(self):
            return self.getTypedRuleContext(MiniGoParser.MultidimarrayContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_arrayreturn




    def arrayreturn(self):

        localctx = MiniGoParser.ArrayreturnContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_arrayreturn)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 427 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 424
                self.match(MiniGoParser.T__15)
                self.state = 425
                self.match(MiniGoParser.INTLIT)
                self.state = 426
                self.match(MiniGoParser.T__16)
                self.state = 429 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==16):
                    break

            self.state = 432
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==57:
                self.state = 431
                self.multidimarray()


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

        def SEMI(self):
            return self.getToken(MiniGoParser.SEMI, 0)

        def arglist(self):
            return self.getTypedRuleContext(MiniGoParser.ArglistContext,0)


        def getRuleIndex(self):
            return MiniGoParser.RULE_callstmt




    def callstmt(self):

        localctx = MiniGoParser.CallstmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_callstmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 434
            self.match(MiniGoParser.ID)
            self.state = 437
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==25:
                self.state = 435
                self.match(MiniGoParser.T__24)
                self.state = 436
                self.match(MiniGoParser.ID)


            self.state = 439
            self.match(MiniGoParser.T__8)
            self.state = 441
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 51659454319493632) != 0):
                self.state = 440
                self.arglist()


            self.state = 443
            self.match(MiniGoParser.T__9)
            self.state = 444
            self.match(MiniGoParser.SEMI)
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
            self.op = None # Token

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


        def INTLIT(self):
            return self.getToken(MiniGoParser.INTLIT, 0)

        def FLOATLIT(self):
            return self.getToken(MiniGoParser.FLOATLIT, 0)

        def STRINGLIT(self):
            return self.getToken(MiniGoParser.STRINGLIT, 0)

        def KEYWORD(self):
            return self.getToken(MiniGoParser.KEYWORD, 0)

        def arraytype(self):
            return self.getTypedRuleContext(MiniGoParser.ArraytypeContext,0)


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
        _startState = 58
        self.enterRecursionRule(localctx, 58, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 483
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,56,self._ctx)
            if la_ == 1:
                self.state = 447
                self.match(MiniGoParser.T__42)
                self.state = 448
                self.expr(14)
                pass

            elif la_ == 2:
                self.state = 449
                self.match(MiniGoParser.T__8)
                self.state = 450
                self.expr(0)
                self.state = 451
                self.match(MiniGoParser.T__9)
                pass

            elif la_ == 3:
                self.state = 453
                self.match(MiniGoParser.ID)
                pass

            elif la_ == 4:
                self.state = 454
                self.match(MiniGoParser.ID)
                self.state = 455
                self.match(MiniGoParser.T__8)
                self.state = 457
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 51659454319493632) != 0):
                    self.state = 456
                    self.arglist()


                self.state = 459
                self.match(MiniGoParser.T__9)
                pass

            elif la_ == 5:
                self.state = 460
                self.match(MiniGoParser.ID)
                self.state = 461
                self.match(MiniGoParser.T__15)
                self.state = 462
                self.expr(0)
                self.state = 463
                self.match(MiniGoParser.T__16)
                pass

            elif la_ == 6:
                self.state = 465
                self.match(MiniGoParser.ID)
                self.state = 466
                self.match(MiniGoParser.T__24)
                self.state = 467
                self.match(MiniGoParser.ID)
                self.state = 473
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,55,self._ctx)
                if la_ == 1:
                    self.state = 468
                    self.match(MiniGoParser.T__8)
                    self.state = 470
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & 51659454319493632) != 0):
                        self.state = 469
                        self.arglist()


                    self.state = 472
                    self.match(MiniGoParser.T__9)


                pass

            elif la_ == 7:
                self.state = 475
                self.match(MiniGoParser.INTLIT)
                pass

            elif la_ == 8:
                self.state = 476
                self.match(MiniGoParser.FLOATLIT)
                pass

            elif la_ == 9:
                self.state = 477
                self.match(MiniGoParser.STRINGLIT)
                pass

            elif la_ == 10:
                self.state = 478
                self.match(MiniGoParser.KEYWORD)
                pass

            elif la_ == 11:
                self.state = 479
                self.arraytype()
                pass

            elif la_ == 12:
                self.state = 480
                self.match(MiniGoParser.BOOLLIT)
                pass

            elif la_ == 13:
                self.state = 481
                self.match(MiniGoParser.NIL)
                pass

            elif la_ == 14:
                self.state = 482
                self.objdecl()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 499
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,58,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 497
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,57,self._ctx)
                    if la_ == 1:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 485
                        if not self.precpred(self._ctx, 18):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 18)")
                        self.state = 486
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 7516192768) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 487
                        self.expr(19)
                        pass

                    elif la_ == 2:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 488
                        if not self.precpred(self._ctx, 17):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 17)")
                        self.state = 489
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==33 or _la==34):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 490
                        self.expr(18)
                        pass

                    elif la_ == 3:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 491
                        if not self.precpred(self._ctx, 16):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 16)")
                        self.state = 492
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 2164663517184) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 493
                        self.expr(17)
                        pass

                    elif la_ == 4:
                        localctx = MiniGoParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 494
                        if not self.precpred(self._ctx, 15):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 15)")
                        self.state = 495
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==41 or _la==42):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 496
                        self.expr(16)
                        pass

             
                self.state = 501
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,58,self._ctx)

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
        self.enterRule(localctx, 60, self.RULE_arglist)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 502
            self.expr(0)
            self.state = 507
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 503
                self.match(MiniGoParser.T__1)
                self.state = 504
                self.expr(0)
                self.state = 509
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
        self._predicates[29] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 18)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 17)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 16)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 15)
         




