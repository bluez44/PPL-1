# Generated from main/minigo/parser/MiniGo.g4 by ANTLR 4.9.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO


def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3B")
        buf.write("\u0201\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\4\16")
        buf.write("\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23\t\23")
        buf.write("\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30\4\31")
        buf.write("\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\4\36\t\36")
        buf.write("\4\37\t\37\4 \t \3\2\6\2B\n\2\r\2\16\2C\3\2\3\2\3\3\3")
        buf.write("\3\3\3\3\3\5\3L\n\3\3\4\3\4\3\4\7\4Q\n\4\f\4\16\4T\13")
        buf.write("\4\3\4\3\4\3\4\3\4\3\4\3\4\7\4\\\n\4\f\4\16\4_\13\4\3")
        buf.write("\4\5\4b\n\4\3\4\3\4\3\4\3\4\7\4h\n\4\f\4\16\4k\13\4\3")
        buf.write("\4\5\4n\n\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\7\4y\n")
        buf.write("\4\f\4\16\4|\13\4\3\4\3\4\3\4\5\4\u0081\n\4\3\4\5\4\u0084")
        buf.write("\n\4\3\5\3\5\3\5\3\5\5\5\u008a\n\5\3\5\3\5\3\6\3\6\3\6")
        buf.write("\3\6\5\6\u0092\n\6\3\6\3\6\3\7\3\7\3\7\3\7\3\7\3\7\3\7")
        buf.write("\3\7\3\7\5\7\u009f\n\7\3\b\3\b\3\b\3\b\7\b\u00a5\n\b\f")
        buf.write("\b\16\b\u00a8\13\b\3\b\3\b\3\t\3\t\3\t\3\t\3\t\7\t\u00b1")
        buf.write("\n\t\f\t\16\t\u00b4\13\t\3\t\3\t\3\t\3\n\3\n\3\n\3\n\3")
        buf.write("\n\3\n\7\n\u00bf\n\n\f\n\16\n\u00c2\13\n\3\n\3\n\3\13")
        buf.write("\3\13\3\13\3\13\3\13\5\13\u00cb\n\13\3\13\3\13\5\13\u00cf")
        buf.write("\n\13\3\13\7\13\u00d2\n\13\f\13\16\13\u00d5\13\13\3\13")
        buf.write("\3\13\3\f\3\f\3\f\3\f\5\f\u00dd\n\f\3\f\3\f\3\f\3\f\3")
        buf.write("\f\5\f\u00e4\n\f\3\f\5\f\u00e7\n\f\3\f\3\f\3\f\3\f\3\f")
        buf.write("\3\f\7\f\u00ef\n\f\f\f\16\f\u00f2\13\f\3\f\3\f\5\f\u00f6")
        buf.write("\n\f\3\f\5\f\u00f9\n\f\3\f\5\f\u00fc\n\f\3\f\3\f\5\f\u0100")
        buf.write("\n\f\3\r\3\r\3\r\7\r\u0105\n\r\f\r\16\r\u0108\13\r\3\16")
        buf.write("\3\16\3\16\7\16\u010d\n\16\f\16\16\16\u0110\13\16\3\16")
        buf.write("\3\16\3\17\3\17\3\17\3\17\3\17\3\17\5\17\u011a\n\17\3")
        buf.write("\20\3\20\3\20\6\20\u011f\n\20\r\20\16\20\u0120\3\20\5")
        buf.write("\20\u0124\n\20\3\20\5\20\u0127\n\20\3\21\3\21\3\21\3\21")
        buf.write("\7\21\u012d\n\21\f\21\16\21\u0130\13\21\3\21\3\21\3\21")
        buf.write("\5\21\u0135\n\21\3\21\3\21\3\21\5\21\u013a\n\21\7\21\u013c")
        buf.write("\n\21\f\21\16\21\u013f\13\21\5\21\u0141\n\21\3\21\3\21")
        buf.write("\3\22\3\22\7\22\u0147\n\22\f\22\16\22\u014a\13\22\3\22")
        buf.write("\3\22\5\22\u014e\n\22\3\23\3\23\3\24\3\24\3\24\3\24\3")
        buf.write("\24\3\24\3\24\3\24\3\24\5\24\u015b\n\24\3\25\3\25\3\25")
        buf.write("\3\25\5\25\u0161\n\25\3\26\3\26\3\26\3\26\3\26\3\26\3")
        buf.write("\26\3\26\3\26\5\26\u016c\n\26\3\27\3\27\3\27\3\27\3\27")
        buf.write("\5\27\u0173\n\27\3\30\3\30\3\30\3\30\3\30\3\30\3\30\3")
        buf.write("\30\3\30\3\30\5\30\u017f\n\30\3\30\3\30\5\30\u0183\n\30")
        buf.write("\3\30\3\30\3\30\5\30\u0188\n\30\3\30\3\30\3\31\3\31\3")
        buf.write("\31\3\32\3\32\3\32\3\33\3\33\3\33\3\33\5\33\u0196\n\33")
        buf.write("\3\33\3\33\3\34\3\34\3\34\3\34\3\34\3\34\3\34\7\34\u01a1")
        buf.write("\n\34\f\34\16\34\u01a4\13\34\3\34\3\34\3\34\3\34\3\34")
        buf.write("\3\35\3\35\3\35\6\35\u01ae\n\35\r\35\16\35\u01af\3\35")
        buf.write("\5\35\u01b3\n\35\3\36\3\36\3\36\5\36\u01b8\n\36\3\36\3")
        buf.write("\36\5\36\u01bc\n\36\3\36\3\36\3\36\3\37\3\37\3\37\3\37")
        buf.write("\3\37\3\37\3\37\3\37\3\37\3\37\3\37\5\37\u01cc\n\37\3")
        buf.write("\37\3\37\3\37\3\37\3\37\3\37\3\37\3\37\3\37\3\37\3\37")
        buf.write("\5\37\u01d9\n\37\3\37\5\37\u01dc\n\37\3\37\3\37\3\37\3")
        buf.write("\37\3\37\3\37\3\37\3\37\5\37\u01e6\n\37\3\37\3\37\3\37")
        buf.write("\3\37\3\37\3\37\3\37\3\37\3\37\3\37\3\37\3\37\7\37\u01f4")
        buf.write("\n\37\f\37\16\37\u01f7\13\37\3 \3 \3 \7 \u01fc\n \f \16")
        buf.write(" \u01ff\13 \3 \2\3<!\2\4\6\b\n\f\16\20\22\24\26\30\32")
        buf.write("\34\36 \"$&(*,.\60\62\64\668:<>\2\b\4\2\64\64\66\66\3")
        buf.write("\2\25\32\3\2 \"\3\2#$\3\2%*\3\2+,\2\u0242\2A\3\2\2\2\4")
        buf.write("K\3\2\2\2\6M\3\2\2\2\b\u0085\3\2\2\2\n\u008d\3\2\2\2\f")
        buf.write("\u0095\3\2\2\2\16\u00a0\3\2\2\2\20\u00ab\3\2\2\2\22\u00b8")
        buf.write("\3\2\2\2\24\u00c5\3\2\2\2\26\u00d8\3\2\2\2\30\u0101\3")
        buf.write("\2\2\2\32\u0109\3\2\2\2\34\u0119\3\2\2\2\36\u011e\3\2")
        buf.write("\2\2 \u0128\3\2\2\2\"\u0144\3\2\2\2$\u014f\3\2\2\2&\u015a")
        buf.write("\3\2\2\2(\u015c\3\2\2\2*\u016b\3\2\2\2,\u016d\3\2\2\2")
        buf.write(".\u0174\3\2\2\2\60\u018b\3\2\2\2\62\u018e\3\2\2\2\64\u0191")
        buf.write("\3\2\2\2\66\u0199\3\2\2\28\u01ad\3\2\2\2:\u01b4\3\2\2")
        buf.write("\2<\u01e5\3\2\2\2>\u01f8\3\2\2\2@B\5\4\3\2A@\3\2\2\2B")
        buf.write("C\3\2\2\2CA\3\2\2\2CD\3\2\2\2DE\3\2\2\2EF\7\2\2\3F\3\3")
        buf.write("\2\2\2GL\5\6\4\2HL\5\b\5\2IL\5\n\6\2JL\5\26\f\2KG\3\2")
        buf.write("\2\2KH\3\2\2\2KI\3\2\2\2KJ\3\2\2\2L\5\3\2\2\2MR\7\3\2")
        buf.write("\2NO\7\64\2\2OQ\7\4\2\2PN\3\2\2\2QT\3\2\2\2RP\3\2\2\2")
        buf.write("RS\3\2\2\2SU\3\2\2\2TR\3\2\2\2U\u0080\7\64\2\2Va\5\34")
        buf.write("\17\2W]\7\5\2\2XY\5<\37\2YZ\7\4\2\2Z\\\3\2\2\2[X\3\2\2")
        buf.write("\2\\_\3\2\2\2][\3\2\2\2]^\3\2\2\2^`\3\2\2\2_]\3\2\2\2")
        buf.write("`b\5<\37\2aW\3\2\2\2ab\3\2\2\2bn\3\2\2\2ci\7\5\2\2de\5")
        buf.write("<\37\2ef\7\4\2\2fh\3\2\2\2gd\3\2\2\2hk\3\2\2\2ig\3\2\2")
        buf.write("\2ij\3\2\2\2jl\3\2\2\2ki\3\2\2\2ln\5<\37\2mV\3\2\2\2m")
        buf.write("c\3\2\2\2n\u0081\3\2\2\2op\7\5\2\2p\u0081\5\36\20\2qr")
        buf.write("\7\64\2\2rs\7\5\2\2st\7\64\2\2tz\7;\2\2uv\5\f\7\2vw\7")
        buf.write("\4\2\2wy\3\2\2\2xu\3\2\2\2y|\3\2\2\2zx\3\2\2\2z{\3\2\2")
        buf.write("\2{}\3\2\2\2|z\3\2\2\2}~\5\f\7\2~\177\7<\2\2\177\u0081")
        buf.write("\3\2\2\2\u0080m\3\2\2\2\u0080o\3\2\2\2\u0080q\3\2\2\2")
        buf.write("\u0081\u0083\3\2\2\2\u0082\u0084\7>\2\2\u0083\u0082\3")
        buf.write("\2\2\2\u0083\u0084\3\2\2\2\u0084\7\3\2\2\2\u0085\u0086")
        buf.write("\7\6\2\2\u0086\u0089\7\64\2\2\u0087\u0088\7\5\2\2\u0088")
        buf.write("\u008a\5<\37\2\u0089\u0087\3\2\2\2\u0089\u008a\3\2\2\2")
        buf.write("\u008a\u008b\3\2\2\2\u008b\u008c\7>\2\2\u008c\t\3\2\2")
        buf.write("\2\u008d\u008e\7\7\2\2\u008e\u0091\7\64\2\2\u008f\u0092")
        buf.write("\5\22\n\2\u0090\u0092\5\24\13\2\u0091\u008f\3\2\2\2\u0091")
        buf.write("\u0090\3\2\2\2\u0092\u0093\3\2\2\2\u0093\u0094\7>\2\2")
        buf.write("\u0094\13\3\2\2\2\u0095\u0096\7\64\2\2\u0096\u009e\7\b")
        buf.write("\2\2\u0097\u009f\7\66\2\2\u0098\u009f\7\67\2\2\u0099\u009f")
        buf.write("\79\2\2\u009a\u009f\7\62\2\2\u009b\u009f\7\61\2\2\u009c")
        buf.write("\u009f\5\36\20\2\u009d\u009f\5\16\b\2\u009e\u0097\3\2")
        buf.write("\2\2\u009e\u0098\3\2\2\2\u009e\u0099\3\2\2\2\u009e\u009a")
        buf.write("\3\2\2\2\u009e\u009b\3\2\2\2\u009e\u009c\3\2\2\2\u009e")
        buf.write("\u009d\3\2\2\2\u009f\r\3\2\2\2\u00a0\u00a1\7;\2\2\u00a1")
        buf.write("\u00a6\5<\37\2\u00a2\u00a3\7\4\2\2\u00a3\u00a5\5<\37\2")
        buf.write("\u00a4\u00a2\3\2\2\2\u00a5\u00a8\3\2\2\2\u00a6\u00a4\3")
        buf.write("\2\2\2\u00a6\u00a7\3\2\2\2\u00a7\u00a9\3\2\2\2\u00a8\u00a6")
        buf.write("\3\2\2\2\u00a9\u00aa\7<\2\2\u00aa\17\3\2\2\2\u00ab\u00ac")
        buf.write("\7\64\2\2\u00ac\u00b2\7;\2\2\u00ad\u00ae\5\f\7\2\u00ae")
        buf.write("\u00af\7\4\2\2\u00af\u00b1\3\2\2\2\u00b0\u00ad\3\2\2\2")
        buf.write("\u00b1\u00b4\3\2\2\2\u00b2\u00b0\3\2\2\2\u00b2\u00b3\3")
        buf.write("\2\2\2\u00b3\u00b5\3\2\2\2\u00b4\u00b2\3\2\2\2\u00b5\u00b6")
        buf.write("\5\f\7\2\u00b6\u00b7\7<\2\2\u00b7\21\3\2\2\2\u00b8\u00b9")
        buf.write("\7\t\2\2\u00b9\u00c0\7;\2\2\u00ba\u00bb\7\64\2\2\u00bb")
        buf.write("\u00bc\5\34\17\2\u00bc\u00bd\7>\2\2\u00bd\u00bf\3\2\2")
        buf.write("\2\u00be\u00ba\3\2\2\2\u00bf\u00c2\3\2\2\2\u00c0\u00be")
        buf.write("\3\2\2\2\u00c0\u00c1\3\2\2\2\u00c1\u00c3\3\2\2\2\u00c2")
        buf.write("\u00c0\3\2\2\2\u00c3\u00c4\7<\2\2\u00c4\23\3\2\2\2\u00c5")
        buf.write("\u00c6\7\n\2\2\u00c6\u00d3\7;\2\2\u00c7\u00c8\7\64\2\2")
        buf.write("\u00c8\u00ca\7\13\2\2\u00c9\u00cb\5\30\r\2\u00ca\u00c9")
        buf.write("\3\2\2\2\u00ca\u00cb\3\2\2\2\u00cb\u00cc\3\2\2\2\u00cc")
        buf.write("\u00ce\7\f\2\2\u00cd\u00cf\5\34\17\2\u00ce\u00cd\3\2\2")
        buf.write("\2\u00ce\u00cf\3\2\2\2\u00cf\u00d0\3\2\2\2\u00d0\u00d2")
        buf.write("\7>\2\2\u00d1\u00c7\3\2\2\2\u00d2\u00d5\3\2\2\2\u00d3")
        buf.write("\u00d1\3\2\2\2\u00d3\u00d4\3\2\2\2\u00d4\u00d6\3\2\2\2")
        buf.write("\u00d5\u00d3\3\2\2\2\u00d6\u00d7\7<\2\2\u00d7\25\3\2\2")
        buf.write("\2\u00d8\u00f8\7\r\2\2\u00d9\u00da\7\64\2\2\u00da\u00dc")
        buf.write("\7\13\2\2\u00db\u00dd\5\30\r\2\u00dc\u00db\3\2\2\2\u00dc")
        buf.write("\u00dd\3\2\2\2\u00dd\u00de\3\2\2\2\u00de\u00f9\7\f\2\2")
        buf.write("\u00df\u00e0\7\13\2\2\u00e0\u00e3\7\64\2\2\u00e1\u00e4")
        buf.write("\5\34\17\2\u00e2\u00e4\7\64\2\2\u00e3\u00e1\3\2\2\2\u00e3")
        buf.write("\u00e2\3\2\2\2\u00e4\u00e5\3\2\2\2\u00e5\u00e7\7\f\2\2")
        buf.write("\u00e6\u00df\3\2\2\2\u00e6\u00e7\3\2\2\2\u00e7\u00e8\3")
        buf.write("\2\2\2\u00e8\u00e9\7\64\2\2\u00e9\u00f5\7\13\2\2\u00ea")
        buf.write("\u00eb\7\64\2\2\u00eb\u00ec\5\34\17\2\u00ec\u00ed\7\4")
        buf.write("\2\2\u00ed\u00ef\3\2\2\2\u00ee\u00ea\3\2\2\2\u00ef\u00f2")
        buf.write("\3\2\2\2\u00f0\u00ee\3\2\2\2\u00f0\u00f1\3\2\2\2\u00f1")
        buf.write("\u00f3\3\2\2\2\u00f2\u00f0\3\2\2\2\u00f3\u00f4\7\64\2")
        buf.write("\2\u00f4\u00f6\5\34\17\2\u00f5\u00f0\3\2\2\2\u00f5\u00f6")
        buf.write("\3\2\2\2\u00f6\u00f7\3\2\2\2\u00f7\u00f9\7\f\2\2\u00f8")
        buf.write("\u00d9\3\2\2\2\u00f8\u00e6\3\2\2\2\u00f9\u00fb\3\2\2\2")
        buf.write("\u00fa\u00fc\5\34\17\2\u00fb\u00fa\3\2\2\2\u00fb\u00fc")
        buf.write("\3\2\2\2\u00fc\u00fd\3\2\2\2\u00fd\u00ff\5\"\22\2\u00fe")
        buf.write("\u0100\7>\2\2\u00ff\u00fe\3\2\2\2\u00ff\u0100\3\2\2\2")
        buf.write("\u0100\27\3\2\2\2\u0101\u0106\5\32\16\2\u0102\u0103\7")
        buf.write("\4\2\2\u0103\u0105\5\32\16\2\u0104\u0102\3\2\2\2\u0105")
        buf.write("\u0108\3\2\2\2\u0106\u0104\3\2\2\2\u0106\u0107\3\2\2\2")
        buf.write("\u0107\31\3\2\2\2\u0108\u0106\3\2\2\2\u0109\u010e\7\64")
        buf.write("\2\2\u010a\u010b\7\4\2\2\u010b\u010d\7\64\2\2\u010c\u010a")
        buf.write("\3\2\2\2\u010d\u0110\3\2\2\2\u010e\u010c\3\2\2\2\u010e")
        buf.write("\u010f\3\2\2\2\u010f\u0111\3\2\2\2\u0110\u010e\3\2\2\2")
        buf.write("\u0111\u0112\5\34\17\2\u0112\33\3\2\2\2\u0113\u011a\7")
        buf.write("\16\2\2\u0114\u011a\7\17\2\2\u0115\u011a\7\20\2\2\u0116")
        buf.write("\u011a\7\21\2\2\u0117\u011a\7\64\2\2\u0118\u011a\5\36")
        buf.write("\20\2\u0119\u0113\3\2\2\2\u0119\u0114\3\2\2\2\u0119\u0115")
        buf.write("\3\2\2\2\u0119\u0116\3\2\2\2\u0119\u0117\3\2\2\2\u0119")
        buf.write("\u0118\3\2\2\2\u011a\35\3\2\2\2\u011b\u011c\7\22\2\2\u011c")
        buf.write("\u011d\t\2\2\2\u011d\u011f\7\23\2\2\u011e\u011b\3\2\2")
        buf.write("\2\u011f\u0120\3\2\2\2\u0120\u011e\3\2\2\2\u0120\u0121")
        buf.write("\3\2\2\2\u0121\u0123\3\2\2\2\u0122\u0124\5\34\17\2\u0123")
        buf.write("\u0122\3\2\2\2\u0123\u0124\3\2\2\2\u0124\u0126\3\2\2\2")
        buf.write("\u0125\u0127\5 \21\2\u0126\u0125\3\2\2\2\u0126\u0127\3")
        buf.write("\2\2\2\u0127\37\3\2\2\2\u0128\u0140\7;\2\2\u0129\u012a")
        buf.write("\5 \21\2\u012a\u012b\7\4\2\2\u012b\u012d\3\2\2\2\u012c")
        buf.write("\u0129\3\2\2\2\u012d\u0130\3\2\2\2\u012e\u012c\3\2\2\2")
        buf.write("\u012e\u012f\3\2\2\2\u012f\u0131\3\2\2\2\u0130\u012e\3")
        buf.write("\2\2\2\u0131\u0141\5 \21\2\u0132\u0135\5\20\t\2\u0133")
        buf.write("\u0135\5<\37\2\u0134\u0132\3\2\2\2\u0134\u0133\3\2\2\2")
        buf.write("\u0135\u013d\3\2\2\2\u0136\u0139\7\4\2\2\u0137\u013a\5")
        buf.write("<\37\2\u0138\u013a\5\20\t\2\u0139\u0137\3\2\2\2\u0139")
        buf.write("\u0138\3\2\2\2\u013a\u013c\3\2\2\2\u013b\u0136\3\2\2\2")
        buf.write("\u013c\u013f\3\2\2\2\u013d\u013b\3\2\2\2\u013d\u013e\3")
        buf.write("\2\2\2\u013e\u0141\3\2\2\2\u013f\u013d\3\2\2\2\u0140\u012e")
        buf.write("\3\2\2\2\u0140\u0134\3\2\2\2\u0141\u0142\3\2\2\2\u0142")
        buf.write("\u0143\7<\2\2\u0143!\3\2\2\2\u0144\u0148\7;\2\2\u0145")
        buf.write("\u0147\5&\24\2\u0146\u0145\3\2\2\2\u0147\u014a\3\2\2\2")
        buf.write("\u0148\u0146\3\2\2\2\u0148\u0149\3\2\2\2\u0149\u014b\3")
        buf.write("\2\2\2\u014a\u0148\3\2\2\2\u014b\u014d\7<\2\2\u014c\u014e")
        buf.write("\7>\2\2\u014d\u014c\3\2\2\2\u014d\u014e\3\2\2\2\u014e")
        buf.write("#\3\2\2\2\u014f\u0150\7\24\2\2\u0150%\3\2\2\2\u0151\u015b")
        buf.write("\5\6\4\2\u0152\u015b\5\b\5\2\u0153\u015b\5(\25\2\u0154")
        buf.write("\u015b\5,\27\2\u0155\u015b\5.\30\2\u0156\u015b\5\60\31")
        buf.write("\2\u0157\u015b\5\62\32\2\u0158\u015b\5\64\33\2\u0159\u015b")
        buf.write("\5:\36\2\u015a\u0151\3\2\2\2\u015a\u0152\3\2\2\2\u015a")
        buf.write("\u0153\3\2\2\2\u015a\u0154\3\2\2\2\u015a\u0155\3\2\2\2")
        buf.write("\u015a\u0156\3\2\2\2\u015a\u0157\3\2\2\2\u015a\u0158\3")
        buf.write("\2\2\2\u015a\u0159\3\2\2\2\u015b\'\3\2\2\2\u015c\u015d")
        buf.write("\5*\26\2\u015d\u015e\t\3\2\2\u015e\u0160\5<\37\2\u015f")
        buf.write("\u0161\7>\2\2\u0160\u015f\3\2\2\2\u0160\u0161\3\2\2\2")
        buf.write("\u0161)\3\2\2\2\u0162\u016c\7\64\2\2\u0163\u0164\7\64")
        buf.write("\2\2\u0164\u0165\7\22\2\2\u0165\u0166\5<\37\2\u0166\u0167")
        buf.write("\7\23\2\2\u0167\u016c\3\2\2\2\u0168\u0169\7\64\2\2\u0169")
        buf.write("\u016a\7\33\2\2\u016a\u016c\7\64\2\2\u016b\u0162\3\2\2")
        buf.write("\2\u016b\u0163\3\2\2\2\u016b\u0168\3\2\2\2\u016c+\3\2")
        buf.write("\2\2\u016d\u016e\7\34\2\2\u016e\u016f\5<\37\2\u016f\u0172")
        buf.write("\5\"\22\2\u0170\u0171\7\35\2\2\u0171\u0173\5\"\22\2\u0172")
        buf.write("\u0170\3\2\2\2\u0172\u0173\3\2\2\2\u0173-\3\2\2\2\u0174")
        buf.write("\u0187\7\36\2\2\u0175\u0176\5(\25\2\u0176\u0177\7>\2\2")
        buf.write("\u0177\u0178\5<\37\2\u0178\u0179\7>\2\2\u0179\u017a\5")
        buf.write("(\25\2\u017a\u0188\3\2\2\2\u017b\u0188\5<\37\2\u017c\u017f")
        buf.write("\7\64\2\2\u017d\u017f\5$\23\2\u017e\u017c\3\2\2\2\u017e")
        buf.write("\u017d\3\2\2\2\u017f\u0182\3\2\2\2\u0180\u0183\7\64\2")
        buf.write("\2\u0181\u0183\5$\23\2\u0182\u0180\3\2\2\2\u0182\u0181")
        buf.write("\3\2\2\2\u0183\u0184\3\2\2\2\u0184\u0185\7\25\2\2\u0185")
        buf.write("\u0186\7\37\2\2\u0186\u0188\7\64\2\2\u0187\u0175\3\2\2")
        buf.write("\2\u0187\u017b\3\2\2\2\u0187\u017e\3\2\2\2\u0188\u0189")
        buf.write("\3\2\2\2\u0189\u018a\5\"\22\2\u018a/\3\2\2\2\u018b\u018c")
        buf.write("\7/\2\2\u018c\u018d\7>\2\2\u018d\61\3\2\2\2\u018e\u018f")
        buf.write("\7\60\2\2\u018f\u0190\7>\2\2\u0190\63\3\2\2\2\u0191\u0195")
        buf.write("\7.\2\2\u0192\u0196\5<\37\2\u0193\u0196\5\66\34\2\u0194")
        buf.write("\u0196\58\35\2\u0195\u0192\3\2\2\2\u0195\u0193\3\2\2\2")
        buf.write("\u0195\u0194\3\2\2\2\u0195\u0196\3\2\2\2\u0196\u0197\3")
        buf.write("\2\2\2\u0197\u0198\7>\2\2\u0198\65\3\2\2\2\u0199\u019a")
        buf.write("\7\64\2\2\u019a\u01a2\7;\2\2\u019b\u019c\7\64\2\2\u019c")
        buf.write("\u019d\7\b\2\2\u019d\u019e\5<\37\2\u019e\u019f\7\4\2\2")
        buf.write("\u019f\u01a1\3\2\2\2\u01a0\u019b\3\2\2\2\u01a1\u01a4\3")
        buf.write("\2\2\2\u01a2\u01a0\3\2\2\2\u01a2\u01a3\3\2\2\2\u01a3\u01a5")
        buf.write("\3\2\2\2\u01a4\u01a2\3\2\2\2\u01a5\u01a6\7\64\2\2\u01a6")
        buf.write("\u01a7\7\b\2\2\u01a7\u01a8\5<\37\2\u01a8\u01a9\7<\2\2")
        buf.write("\u01a9\67\3\2\2\2\u01aa\u01ab\7\22\2\2\u01ab\u01ac\7\66")
        buf.write("\2\2\u01ac\u01ae\7\23\2\2\u01ad\u01aa\3\2\2\2\u01ae\u01af")
        buf.write("\3\2\2\2\u01af\u01ad\3\2\2\2\u01af\u01b0\3\2\2\2\u01b0")
        buf.write("\u01b2\3\2\2\2\u01b1\u01b3\5 \21\2\u01b2\u01b1\3\2\2\2")
        buf.write("\u01b2\u01b3\3\2\2\2\u01b39\3\2\2\2\u01b4\u01b7\7\64\2")
        buf.write("\2\u01b5\u01b6\7\33\2\2\u01b6\u01b8\7\64\2\2\u01b7\u01b5")
        buf.write("\3\2\2\2\u01b7\u01b8\3\2\2\2\u01b8\u01b9\3\2\2\2\u01b9")
        buf.write("\u01bb\7\13\2\2\u01ba\u01bc\5> \2\u01bb\u01ba\3\2\2\2")
        buf.write("\u01bb\u01bc\3\2\2\2\u01bc\u01bd\3\2\2\2\u01bd\u01be\7")
        buf.write("\f\2\2\u01be\u01bf\7>\2\2\u01bf;\3\2\2\2\u01c0\u01c1\b")
        buf.write("\37\1\2\u01c1\u01c2\7-\2\2\u01c2\u01e6\5<\37\20\u01c3")
        buf.write("\u01c4\7\13\2\2\u01c4\u01c5\5<\37\2\u01c5\u01c6\7\f\2")
        buf.write("\2\u01c6\u01e6\3\2\2\2\u01c7\u01e6\7\64\2\2\u01c8\u01c9")
        buf.write("\7\64\2\2\u01c9\u01cb\7\13\2\2\u01ca\u01cc\5> \2\u01cb")
        buf.write("\u01ca\3\2\2\2\u01cb\u01cc\3\2\2\2\u01cc\u01cd\3\2\2\2")
        buf.write("\u01cd\u01e6\7\f\2\2\u01ce\u01cf\7\64\2\2\u01cf\u01d0")
        buf.write("\7\22\2\2\u01d0\u01d1\5<\37\2\u01d1\u01d2\7\23\2\2\u01d2")
        buf.write("\u01e6\3\2\2\2\u01d3\u01d4\7\64\2\2\u01d4\u01d5\7\33\2")
        buf.write("\2\u01d5\u01db\7\64\2\2\u01d6\u01d8\7\13\2\2\u01d7\u01d9")
        buf.write("\5> \2\u01d8\u01d7\3\2\2\2\u01d8\u01d9\3\2\2\2\u01d9\u01da")
        buf.write("\3\2\2\2\u01da\u01dc\7\f\2\2\u01db\u01d6\3\2\2\2\u01db")
        buf.write("\u01dc\3\2\2\2\u01dc\u01e6\3\2\2\2\u01dd\u01e6\7\66\2")
        buf.write("\2\u01de\u01e6\7\67\2\2\u01df\u01e6\79\2\2\u01e0\u01e6")
        buf.write("\7\63\2\2\u01e1\u01e6\5\36\20\2\u01e2\u01e6\7\62\2\2\u01e3")
        buf.write("\u01e6\7\61\2\2\u01e4\u01e6\5\20\t\2\u01e5\u01c0\3\2\2")
        buf.write("\2\u01e5\u01c3\3\2\2\2\u01e5\u01c7\3\2\2\2\u01e5\u01c8")
        buf.write("\3\2\2\2\u01e5\u01ce\3\2\2\2\u01e5\u01d3\3\2\2\2\u01e5")
        buf.write("\u01dd\3\2\2\2\u01e5\u01de\3\2\2\2\u01e5\u01df\3\2\2\2")
        buf.write("\u01e5\u01e0\3\2\2\2\u01e5\u01e1\3\2\2\2\u01e5\u01e2\3")
        buf.write("\2\2\2\u01e5\u01e3\3\2\2\2\u01e5\u01e4\3\2\2\2\u01e6\u01f5")
        buf.write("\3\2\2\2\u01e7\u01e8\f\24\2\2\u01e8\u01e9\t\4\2\2\u01e9")
        buf.write("\u01f4\5<\37\25\u01ea\u01eb\f\23\2\2\u01eb\u01ec\t\5\2")
        buf.write("\2\u01ec\u01f4\5<\37\24\u01ed\u01ee\f\22\2\2\u01ee\u01ef")
        buf.write("\t\6\2\2\u01ef\u01f4\5<\37\23\u01f0\u01f1\f\21\2\2\u01f1")
        buf.write("\u01f2\t\7\2\2\u01f2\u01f4\5<\37\22\u01f3\u01e7\3\2\2")
        buf.write("\2\u01f3\u01ea\3\2\2\2\u01f3\u01ed\3\2\2\2\u01f3\u01f0")
        buf.write("\3\2\2\2\u01f4\u01f7\3\2\2\2\u01f5\u01f3\3\2\2\2\u01f5")
        buf.write("\u01f6\3\2\2\2\u01f6=\3\2\2\2\u01f7\u01f5\3\2\2\2\u01f8")
        buf.write("\u01fd\5<\37\2\u01f9\u01fa\7\4\2\2\u01fa\u01fc\5<\37\2")
        buf.write("\u01fb\u01f9\3\2\2\2\u01fc\u01ff\3\2\2\2\u01fd\u01fb\3")
        buf.write("\2\2\2\u01fd\u01fe\3\2\2\2\u01fe?\3\2\2\2\u01ff\u01fd")
        buf.write("\3\2\2\2>CKR]aimz\u0080\u0083\u0089\u0091\u009e\u00a6")
        buf.write("\u00b2\u00c0\u00ca\u00ce\u00d3\u00dc\u00e3\u00e6\u00f0")
        buf.write("\u00f5\u00f8\u00fb\u00ff\u0106\u010e\u0119\u0120\u0123")
        buf.write("\u0126\u012e\u0134\u0139\u013d\u0140\u0148\u014d\u015a")
        buf.write("\u0160\u016b\u0172\u017e\u0182\u0187\u0195\u01a2\u01af")
        buf.write("\u01b2\u01b7\u01bb\u01cb\u01d8\u01db\u01e5\u01f3\u01f5")
        buf.write("\u01fd")
        return buf.getvalue()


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
                     "'\n'" ]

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
        self.checkVersion("4.9.2")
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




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
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__3) | (1 << MiniGoParser.T__4) | (1 << MiniGoParser.T__10))) != 0)):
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDecl" ):
                return visitor.visitDecl(self)
            else:
                return visitor.visitChildren(self)




    def decl(self):

        localctx = MiniGoParser.DeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_decl)
        try:
            self.state = 73
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__0]:
                self.enterOuterAlt(localctx, 1)
                self.state = 69
                self.vardecl()
                pass
            elif token in [MiniGoParser.T__3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 70
                self.constdecl()
                pass
            elif token in [MiniGoParser.T__4]:
                self.enterOuterAlt(localctx, 3)
                self.state = 71
                self.typedef()
                pass
            elif token in [MiniGoParser.T__10]:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVardecl" ):
                return visitor.visitVardecl(self)
            else:
                return visitor.visitChildren(self)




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
                if token in [MiniGoParser.T__11, MiniGoParser.T__12, MiniGoParser.T__13, MiniGoParser.T__14, MiniGoParser.T__15, MiniGoParser.ID]:
                    self.state = 84
                    self.datatype()
                    self.state = 95
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==MiniGoParser.T__2:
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
                elif token in [MiniGoParser.T__2]:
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
            if _la==MiniGoParser.SEMI:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConstdecl" ):
                return visitor.visitConstdecl(self)
            else:
                return visitor.visitChildren(self)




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
            if _la==MiniGoParser.T__2:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTypedef" ):
                return visitor.visitTypedef(self)
            else:
                return visitor.visitChildren(self)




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
            if token in [MiniGoParser.T__6]:
                self.state = 141
                self.structdecl()
                pass
            elif token in [MiniGoParser.T__7]:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncVar" ):
                return visitor.visitFuncVar(self)
            else:
                return visitor.visitChildren(self)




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
            if token in [MiniGoParser.INTLIT]:
                self.state = 149
                self.match(MiniGoParser.INTLIT)
                pass
            elif token in [MiniGoParser.FLOATLIT]:
                self.state = 150
                self.match(MiniGoParser.FLOATLIT)
                pass
            elif token in [MiniGoParser.STRINGLIT]:
                self.state = 151
                self.match(MiniGoParser.STRINGLIT)
                pass
            elif token in [MiniGoParser.BOOLLIT]:
                self.state = 152
                self.match(MiniGoParser.BOOLLIT)
                pass
            elif token in [MiniGoParser.NIL]:
                self.state = 153
                self.match(MiniGoParser.NIL)
                pass
            elif token in [MiniGoParser.T__15]:
                self.state = 154
                self.arraytype()
                pass
            elif token in [MiniGoParser.LBRACE]:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayVar" ):
                return visitor.visitArrayVar(self)
            else:
                return visitor.visitChildren(self)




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
            while _la==MiniGoParser.T__1:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitObjdecl" ):
                return visitor.visitObjdecl(self)
            else:
                return visitor.visitChildren(self)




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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStructdecl" ):
                return visitor.visitStructdecl(self)
            else:
                return visitor.visitChildren(self)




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
            while _la==MiniGoParser.ID:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInterfacedecl" ):
                return visitor.visitInterfacedecl(self)
            else:
                return visitor.visitChildren(self)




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
            while _la==MiniGoParser.ID:
                self.state = 197
                self.match(MiniGoParser.ID)
                self.state = 198
                self.match(MiniGoParser.T__8)
                self.state = 200
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.ID:
                    self.state = 199
                    self.paramlist()


                self.state = 202
                self.match(MiniGoParser.T__9)
                self.state = 204
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__15) | (1 << MiniGoParser.ID))) != 0):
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncdecl" ):
                return visitor.visitFuncdecl(self)
            else:
                return visitor.visitChildren(self)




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
                if _la==MiniGoParser.ID:
                    self.state = 217
                    self.paramlist()


                self.state = 220
                self.match(MiniGoParser.T__9)
                pass

            elif la_ == 2:
                self.state = 228
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==MiniGoParser.T__8:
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
                if _la==MiniGoParser.ID:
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
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__11) | (1 << MiniGoParser.T__12) | (1 << MiniGoParser.T__13) | (1 << MiniGoParser.T__14) | (1 << MiniGoParser.T__15) | (1 << MiniGoParser.ID))) != 0):
                self.state = 248
                self.datatype()


            self.state = 251
            self.block()
            self.state = 253
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.SEMI:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParamlist" ):
                return visitor.visitParamlist(self)
            else:
                return visitor.visitChildren(self)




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
            while _la==MiniGoParser.T__1:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParam" ):
                return visitor.visitParam(self)
            else:
                return visitor.visitChildren(self)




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
            while _la==MiniGoParser.T__1:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDatatype" ):
                return visitor.visitDatatype(self)
            else:
                return visitor.visitChildren(self)




    def datatype(self):

        localctx = MiniGoParser.DatatypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_datatype)
        try:
            self.state = 279
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [MiniGoParser.T__11]:
                self.enterOuterAlt(localctx, 1)
                self.state = 273
                self.match(MiniGoParser.T__11)
                pass
            elif token in [MiniGoParser.T__12]:
                self.enterOuterAlt(localctx, 2)
                self.state = 274
                self.match(MiniGoParser.T__12)
                pass
            elif token in [MiniGoParser.T__13]:
                self.enterOuterAlt(localctx, 3)
                self.state = 275
                self.match(MiniGoParser.T__13)
                pass
            elif token in [MiniGoParser.T__14]:
                self.enterOuterAlt(localctx, 4)
                self.state = 276
                self.match(MiniGoParser.T__14)
                pass
            elif token in [MiniGoParser.ID]:
                self.enterOuterAlt(localctx, 5)
                self.state = 277
                self.match(MiniGoParser.ID)
                pass
            elif token in [MiniGoParser.T__15]:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArraytype" ):
                return visitor.visitArraytype(self)
            else:
                return visitor.visitChildren(self)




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
                    if not(_la==MiniGoParser.ID or _la==MiniGoParser.INTLIT):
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultidimarray" ):
                return visitor.visitMultidimarray(self)
            else:
                return visitor.visitChildren(self)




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
            if token in [MiniGoParser.LBRACE]:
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
            elif token in [MiniGoParser.T__8, MiniGoParser.T__15, MiniGoParser.T__42, MiniGoParser.NIL, MiniGoParser.BOOLLIT, MiniGoParser.KEYWORD, MiniGoParser.ID, MiniGoParser.INTLIT, MiniGoParser.FLOATLIT, MiniGoParser.STRINGLIT]:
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
                while _la==MiniGoParser.T__1:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlock" ):
                return visitor.visitBlock(self)
            else:
                return visitor.visitChildren(self)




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
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__0) | (1 << MiniGoParser.T__3) | (1 << MiniGoParser.T__25) | (1 << MiniGoParser.T__27) | (1 << MiniGoParser.RETURN) | (1 << MiniGoParser.BREAK) | (1 << MiniGoParser.CONTINUE) | (1 << MiniGoParser.ID))) != 0):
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlank_id" ):
                return visitor.visitBlank_id(self)
            else:
                return visitor.visitChildren(self)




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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStmt" ):
                return visitor.visitStmt(self)
            else:
                return visitor.visitChildren(self)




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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignstmt" ):
                return visitor.visitAssignstmt(self)
            else:
                return visitor.visitChildren(self)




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
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__18) | (1 << MiniGoParser.T__19) | (1 << MiniGoParser.T__20) | (1 << MiniGoParser.T__21) | (1 << MiniGoParser.T__22) | (1 << MiniGoParser.T__23))) != 0)):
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLval" ):
                return visitor.visitLval(self)
            else:
                return visitor.visitChildren(self)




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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfstmt" ):
                return visitor.visitIfstmt(self)
            else:
                return visitor.visitChildren(self)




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
            if _la==MiniGoParser.T__26:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForstmt" ):
                return visitor.visitForstmt(self)
            else:
                return visitor.visitChildren(self)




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
                if token in [MiniGoParser.ID]:
                    self.state = 378
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [MiniGoParser.T__17]:
                    self.state = 379
                    self.blank_id()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 384
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [MiniGoParser.ID]:
                    self.state = 382
                    self.match(MiniGoParser.ID)
                    pass
                elif token in [MiniGoParser.T__17]:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBreakstmt" ):
                return visitor.visitBreakstmt(self)
            else:
                return visitor.visitChildren(self)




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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitContinuestmt" ):
                return visitor.visitContinuestmt(self)
            else:
                return visitor.visitChildren(self)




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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnstmt" ):
                return visitor.visitReturnstmt(self)
            else:
                return visitor.visitChildren(self)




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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitObjreturn" ):
                return visitor.visitObjreturn(self)
            else:
                return visitor.visitChildren(self)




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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayreturn" ):
                return visitor.visitArrayreturn(self)
            else:
                return visitor.visitChildren(self)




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
                if not (_la==MiniGoParser.T__15):
                    break

            self.state = 432
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==MiniGoParser.LBRACE:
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallstmt" ):
                return visitor.visitCallstmt(self)
            else:
                return visitor.visitChildren(self)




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
            if _la==MiniGoParser.T__24:
                self.state = 435
                self.match(MiniGoParser.T__24)
                self.state = 436
                self.match(MiniGoParser.ID)


            self.state = 439
            self.match(MiniGoParser.T__8)
            self.state = 441
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__8) | (1 << MiniGoParser.T__15) | (1 << MiniGoParser.T__42) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.KEYWORD) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)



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
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__8) | (1 << MiniGoParser.T__15) | (1 << MiniGoParser.T__42) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.KEYWORD) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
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
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__8) | (1 << MiniGoParser.T__15) | (1 << MiniGoParser.T__42) | (1 << MiniGoParser.NIL) | (1 << MiniGoParser.BOOLLIT) | (1 << MiniGoParser.KEYWORD) | (1 << MiniGoParser.ID) | (1 << MiniGoParser.INTLIT) | (1 << MiniGoParser.FLOATLIT) | (1 << MiniGoParser.STRINGLIT))) != 0):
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
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__29) | (1 << MiniGoParser.T__30) | (1 << MiniGoParser.T__31))) != 0)):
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
                        if not(_la==MiniGoParser.T__32 or _la==MiniGoParser.T__33):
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
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << MiniGoParser.T__34) | (1 << MiniGoParser.T__35) | (1 << MiniGoParser.T__36) | (1 << MiniGoParser.T__37) | (1 << MiniGoParser.T__38) | (1 << MiniGoParser.T__39))) != 0)):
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
                        if not(_la==MiniGoParser.T__40 or _la==MiniGoParser.T__41):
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

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArglist" ):
                return visitor.visitArglist(self)
            else:
                return visitor.visitChildren(self)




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
            while _la==MiniGoParser.T__1:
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
         




