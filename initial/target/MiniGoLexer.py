# Generated from main/minigo/parser/MiniGo.g4 by ANTLR 4.9.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO


from lexererr import *



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2B")
        buf.write("\u0232\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7")
        buf.write("\t\7\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r")
        buf.write("\4\16\t\16\4\17\t\17\4\20\t\20\4\21\t\21\4\22\t\22\4\23")
        buf.write("\t\23\4\24\t\24\4\25\t\25\4\26\t\26\4\27\t\27\4\30\t\30")
        buf.write("\4\31\t\31\4\32\t\32\4\33\t\33\4\34\t\34\4\35\t\35\4\36")
        buf.write("\t\36\4\37\t\37\4 \t \4!\t!\4\"\t\"\4#\t#\4$\t$\4%\t%")
        buf.write("\4&\t&\4\'\t\'\4(\t(\4)\t)\4*\t*\4+\t+\4,\t,\4-\t-\4.")
        buf.write("\t.\4/\t/\4\60\t\60\4\61\t\61\4\62\t\62\4\63\t\63\4\64")
        buf.write("\t\64\4\65\t\65\4\66\t\66\4\67\t\67\48\t8\49\t9\4:\t:")
        buf.write("\4;\t;\4<\t<\4=\t=\4>\t>\4?\t?\4@\t@\4A\tA\3\2\3\2\3\2")
        buf.write("\3\2\3\3\3\3\3\4\3\4\3\5\3\5\3\5\3\5\3\5\3\5\3\6\3\6\3")
        buf.write("\6\3\6\3\6\3\7\3\7\3\b\3\b\3\b\3\b\3\b\3\b\3\b\3\t\3\t")
        buf.write("\3\t\3\t\3\t\3\t\3\t\3\t\3\t\3\t\3\n\3\n\3\13\3\13\3\f")
        buf.write("\3\f\3\f\3\f\3\f\3\r\3\r\3\r\3\r\3\16\3\16\3\16\3\16\3")
        buf.write("\16\3\16\3\17\3\17\3\17\3\17\3\17\3\17\3\17\3\17\3\20")
        buf.write("\3\20\3\20\3\20\3\20\3\20\3\20\3\21\3\21\3\22\3\22\3\23")
        buf.write("\3\23\3\24\3\24\3\24\3\25\3\25\3\25\3\26\3\26\3\26\3\27")
        buf.write("\3\27\3\27\3\30\3\30\3\30\3\31\3\31\3\31\3\32\3\32\3\33")
        buf.write("\3\33\3\33\3\34\3\34\3\34\3\34\3\34\3\35\3\35\3\35\3\35")
        buf.write("\3\36\3\36\3\36\3\36\3\36\3\36\3\37\3\37\3 \3 \3!\3!\3")
        buf.write("\"\3\"\3#\3#\3$\3$\3$\3%\3%\3%\3&\3&\3\'\3\'\3\'\3(\3")
        buf.write("(\3)\3)\3)\3*\3*\3*\3+\3+\3+\3,\3,\3-\3-\3-\3-\3-\3-\3")
        buf.write("-\3.\3.\3.\3.\3.\3.\3/\3/\3/\3/\3/\3/\3/\3/\3/\3\60\3")
        buf.write("\60\3\60\3\60\3\61\3\61\3\61\3\61\3\61\3\61\3\61\3\61")
        buf.write("\3\61\5\61\u013d\n\61\3\62\3\62\3\62\3\62\3\62\3\62\3")
        buf.write("\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62\3\62")
        buf.write("\3\62\3\62\3\62\5\62\u017f\n\62\3\63\3\63\7\63\u0183\n")
        buf.write("\63\f\63\16\63\u0186\13\63\3\64\3\64\3\64\3\64\3\64\3")
        buf.write("\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64")
        buf.write("\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64\3\64")
        buf.write("\3\64\3\64\5\64\u01a5\n\64\3\65\3\65\3\65\7\65\u01aa\n")
        buf.write("\65\f\65\16\65\u01ad\13\65\3\65\3\65\3\65\6\65\u01b2\n")
        buf.write("\65\r\65\16\65\u01b3\3\65\3\65\3\65\6\65\u01b9\n\65\r")
        buf.write("\65\16\65\u01ba\3\65\3\65\3\65\6\65\u01c0\n\65\r\65\16")
        buf.write("\65\u01c1\5\65\u01c4\n\65\3\66\6\66\u01c7\n\66\r\66\16")
        buf.write("\66\u01c8\3\66\3\66\7\66\u01cd\n\66\f\66\16\66\u01d0\13")
        buf.write("\66\3\66\3\66\5\66\u01d4\n\66\3\66\6\66\u01d7\n\66\r\66")
        buf.write("\16\66\u01d8\5\66\u01db\n\66\3\67\3\67\3\67\3\67\7\67")
        buf.write("\u01e1\n\67\f\67\16\67\u01e4\13\67\3\67\3\67\3\67\38\3")
        buf.write("8\38\38\78\u01ed\n8\f8\168\u01f0\138\38\38\39\39\39\3")
        buf.write("9\79\u01f8\n9\f9\169\u01fb\139\39\39\3:\3:\3;\3;\3<\3")
        buf.write("<\3=\3=\3>\6>\u0208\n>\r>\16>\u0209\3>\3>\3?\3?\3?\3?")
        buf.write("\7?\u0212\n?\f?\16?\u0215\13?\3?\3?\6?\u0219\n?\r?\16")
        buf.write("?\u021a\3?\7?\u021e\n?\f?\16?\u0221\13?\3?\3?\3?\3?\6")
        buf.write("?\u0227\n?\r?\16?\u0228\5?\u022b\n?\3?\3?\3@\3@\3A\3A")
        buf.write("\3\u021f\2B\3\3\5\4\7\5\t\6\13\7\r\b\17\t\21\n\23\13\25")
        buf.write("\f\27\r\31\16\33\17\35\20\37\21!\22#\23%\24\'\25)\26+")
        buf.write("\27-\30/\31\61\32\63\33\65\34\67\359\36;\37= ?!A\"C#E")
        buf.write("$G%I&K\'M(O)Q*S+U,W-Y.[/]\60_\61a\62c\63e\64g\65i\66k")
        buf.write("\67m8o9q:s;u<w=y>{?}@\177A\u0081B\3\2\26\5\2C\\aac|\6")
        buf.write("\2\62;C\\aac|\6\2\'\',-//\61\61\4\2\60\60??\3\2\63;\3")
        buf.write("\2\62;\4\2DDdd\3\2\62\63\4\2QQqq\3\2\629\4\2ZZzz\5\2\62")
        buf.write(";CHch\4\2GGgg\4\2--//\4\2$$^^\7\2$$^^ppttvv\5\2\f\f$$")
        buf.write("^^\t\2*+..<<]]__}}\177\177\5\2\13\13\16\17\"\"\3\2\f\f")
        buf.write("\2\u026e\2\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2")
        buf.write("\2\2\13\3\2\2\2\2\r\3\2\2\2\2\17\3\2\2\2\2\21\3\2\2\2")
        buf.write("\2\23\3\2\2\2\2\25\3\2\2\2\2\27\3\2\2\2\2\31\3\2\2\2\2")
        buf.write("\33\3\2\2\2\2\35\3\2\2\2\2\37\3\2\2\2\2!\3\2\2\2\2#\3")
        buf.write("\2\2\2\2%\3\2\2\2\2\'\3\2\2\2\2)\3\2\2\2\2+\3\2\2\2\2")
        buf.write("-\3\2\2\2\2/\3\2\2\2\2\61\3\2\2\2\2\63\3\2\2\2\2\65\3")
        buf.write("\2\2\2\2\67\3\2\2\2\29\3\2\2\2\2;\3\2\2\2\2=\3\2\2\2\2")
        buf.write("?\3\2\2\2\2A\3\2\2\2\2C\3\2\2\2\2E\3\2\2\2\2G\3\2\2\2")
        buf.write("\2I\3\2\2\2\2K\3\2\2\2\2M\3\2\2\2\2O\3\2\2\2\2Q\3\2\2")
        buf.write("\2\2S\3\2\2\2\2U\3\2\2\2\2W\3\2\2\2\2Y\3\2\2\2\2[\3\2")
        buf.write("\2\2\2]\3\2\2\2\2_\3\2\2\2\2a\3\2\2\2\2c\3\2\2\2\2e\3")
        buf.write("\2\2\2\2g\3\2\2\2\2i\3\2\2\2\2k\3\2\2\2\2m\3\2\2\2\2o")
        buf.write("\3\2\2\2\2q\3\2\2\2\2s\3\2\2\2\2u\3\2\2\2\2w\3\2\2\2\2")
        buf.write("y\3\2\2\2\2{\3\2\2\2\2}\3\2\2\2\2\177\3\2\2\2\2\u0081")
        buf.write("\3\2\2\2\3\u0083\3\2\2\2\5\u0087\3\2\2\2\7\u0089\3\2\2")
        buf.write("\2\t\u008b\3\2\2\2\13\u0091\3\2\2\2\r\u0096\3\2\2\2\17")
        buf.write("\u0098\3\2\2\2\21\u009f\3\2\2\2\23\u00a9\3\2\2\2\25\u00ab")
        buf.write("\3\2\2\2\27\u00ad\3\2\2\2\31\u00b2\3\2\2\2\33\u00b6\3")
        buf.write("\2\2\2\35\u00bc\3\2\2\2\37\u00c4\3\2\2\2!\u00cb\3\2\2")
        buf.write("\2#\u00cd\3\2\2\2%\u00cf\3\2\2\2\'\u00d1\3\2\2\2)\u00d4")
        buf.write("\3\2\2\2+\u00d7\3\2\2\2-\u00da\3\2\2\2/\u00dd\3\2\2\2")
        buf.write("\61\u00e0\3\2\2\2\63\u00e3\3\2\2\2\65\u00e5\3\2\2\2\67")
        buf.write("\u00e8\3\2\2\29\u00ed\3\2\2\2;\u00f1\3\2\2\2=\u00f7\3")
        buf.write("\2\2\2?\u00f9\3\2\2\2A\u00fb\3\2\2\2C\u00fd\3\2\2\2E\u00ff")
        buf.write("\3\2\2\2G\u0101\3\2\2\2I\u0104\3\2\2\2K\u0107\3\2\2\2")
        buf.write("M\u0109\3\2\2\2O\u010c\3\2\2\2Q\u010e\3\2\2\2S\u0111\3")
        buf.write("\2\2\2U\u0114\3\2\2\2W\u0117\3\2\2\2Y\u0119\3\2\2\2[\u0120")
        buf.write("\3\2\2\2]\u0126\3\2\2\2_\u012f\3\2\2\2a\u013c\3\2\2\2")
        buf.write("c\u017e\3\2\2\2e\u0180\3\2\2\2g\u01a4\3\2\2\2i\u01c3\3")
        buf.write("\2\2\2k\u01c6\3\2\2\2m\u01dc\3\2\2\2o\u01e8\3\2\2\2q\u01f3")
        buf.write("\3\2\2\2s\u01fe\3\2\2\2u\u0200\3\2\2\2w\u0202\3\2\2\2")
        buf.write("y\u0204\3\2\2\2{\u0207\3\2\2\2}\u022a\3\2\2\2\177\u022e")
        buf.write("\3\2\2\2\u0081\u0230\3\2\2\2\u0083\u0084\7x\2\2\u0084")
        buf.write("\u0085\7c\2\2\u0085\u0086\7t\2\2\u0086\4\3\2\2\2\u0087")
        buf.write("\u0088\7.\2\2\u0088\6\3\2\2\2\u0089\u008a\7?\2\2\u008a")
        buf.write("\b\3\2\2\2\u008b\u008c\7e\2\2\u008c\u008d\7q\2\2\u008d")
        buf.write("\u008e\7p\2\2\u008e\u008f\7u\2\2\u008f\u0090\7v\2\2\u0090")
        buf.write("\n\3\2\2\2\u0091\u0092\7v\2\2\u0092\u0093\7{\2\2\u0093")
        buf.write("\u0094\7r\2\2\u0094\u0095\7g\2\2\u0095\f\3\2\2\2\u0096")
        buf.write("\u0097\7<\2\2\u0097\16\3\2\2\2\u0098\u0099\7u\2\2\u0099")
        buf.write("\u009a\7v\2\2\u009a\u009b\7t\2\2\u009b\u009c\7w\2\2\u009c")
        buf.write("\u009d\7e\2\2\u009d\u009e\7v\2\2\u009e\20\3\2\2\2\u009f")
        buf.write("\u00a0\7k\2\2\u00a0\u00a1\7p\2\2\u00a1\u00a2\7v\2\2\u00a2")
        buf.write("\u00a3\7g\2\2\u00a3\u00a4\7t\2\2\u00a4\u00a5\7h\2\2\u00a5")
        buf.write("\u00a6\7c\2\2\u00a6\u00a7\7e\2\2\u00a7\u00a8\7g\2\2\u00a8")
        buf.write("\22\3\2\2\2\u00a9\u00aa\7*\2\2\u00aa\24\3\2\2\2\u00ab")
        buf.write("\u00ac\7+\2\2\u00ac\26\3\2\2\2\u00ad\u00ae\7h\2\2\u00ae")
        buf.write("\u00af\7w\2\2\u00af\u00b0\7p\2\2\u00b0\u00b1\7e\2\2\u00b1")
        buf.write("\30\3\2\2\2\u00b2\u00b3\7k\2\2\u00b3\u00b4\7p\2\2\u00b4")
        buf.write("\u00b5\7v\2\2\u00b5\32\3\2\2\2\u00b6\u00b7\7h\2\2\u00b7")
        buf.write("\u00b8\7n\2\2\u00b8\u00b9\7q\2\2\u00b9\u00ba\7c\2\2\u00ba")
        buf.write("\u00bb\7v\2\2\u00bb\34\3\2\2\2\u00bc\u00bd\7d\2\2\u00bd")
        buf.write("\u00be\7q\2\2\u00be\u00bf\7q\2\2\u00bf\u00c0\7n\2\2\u00c0")
        buf.write("\u00c1\7g\2\2\u00c1\u00c2\7c\2\2\u00c2\u00c3\7p\2\2\u00c3")
        buf.write("\36\3\2\2\2\u00c4\u00c5\7u\2\2\u00c5\u00c6\7v\2\2\u00c6")
        buf.write("\u00c7\7t\2\2\u00c7\u00c8\7k\2\2\u00c8\u00c9\7p\2\2\u00c9")
        buf.write("\u00ca\7i\2\2\u00ca \3\2\2\2\u00cb\u00cc\7]\2\2\u00cc")
        buf.write("\"\3\2\2\2\u00cd\u00ce\7_\2\2\u00ce$\3\2\2\2\u00cf\u00d0")
        buf.write("\7a\2\2\u00d0&\3\2\2\2\u00d1\u00d2\7<\2\2\u00d2\u00d3")
        buf.write("\7?\2\2\u00d3(\3\2\2\2\u00d4\u00d5\7-\2\2\u00d5\u00d6")
        buf.write("\7?\2\2\u00d6*\3\2\2\2\u00d7\u00d8\7/\2\2\u00d8\u00d9")
        buf.write("\7?\2\2\u00d9,\3\2\2\2\u00da\u00db\7,\2\2\u00db\u00dc")
        buf.write("\7?\2\2\u00dc.\3\2\2\2\u00dd\u00de\7\61\2\2\u00de\u00df")
        buf.write("\7?\2\2\u00df\60\3\2\2\2\u00e0\u00e1\7\'\2\2\u00e1\u00e2")
        buf.write("\7?\2\2\u00e2\62\3\2\2\2\u00e3\u00e4\7\60\2\2\u00e4\64")
        buf.write("\3\2\2\2\u00e5\u00e6\7k\2\2\u00e6\u00e7\7h\2\2\u00e7\66")
        buf.write("\3\2\2\2\u00e8\u00e9\7g\2\2\u00e9\u00ea\7n\2\2\u00ea\u00eb")
        buf.write("\7u\2\2\u00eb\u00ec\7g\2\2\u00ec8\3\2\2\2\u00ed\u00ee")
        buf.write("\7h\2\2\u00ee\u00ef\7q\2\2\u00ef\u00f0\7t\2\2\u00f0:\3")
        buf.write("\2\2\2\u00f1\u00f2\7t\2\2\u00f2\u00f3\7c\2\2\u00f3\u00f4")
        buf.write("\7p\2\2\u00f4\u00f5\7i\2\2\u00f5\u00f6\7g\2\2\u00f6<\3")
        buf.write("\2\2\2\u00f7\u00f8\7,\2\2\u00f8>\3\2\2\2\u00f9\u00fa\7")
        buf.write("\61\2\2\u00fa@\3\2\2\2\u00fb\u00fc\7\'\2\2\u00fcB\3\2")
        buf.write("\2\2\u00fd\u00fe\7-\2\2\u00feD\3\2\2\2\u00ff\u0100\7/")
        buf.write("\2\2\u0100F\3\2\2\2\u0101\u0102\7?\2\2\u0102\u0103\7?")
        buf.write("\2\2\u0103H\3\2\2\2\u0104\u0105\7#\2\2\u0105\u0106\7?")
        buf.write("\2\2\u0106J\3\2\2\2\u0107\u0108\7>\2\2\u0108L\3\2\2\2")
        buf.write("\u0109\u010a\7>\2\2\u010a\u010b\7?\2\2\u010bN\3\2\2\2")
        buf.write("\u010c\u010d\7@\2\2\u010dP\3\2\2\2\u010e\u010f\7@\2\2")
        buf.write("\u010f\u0110\7?\2\2\u0110R\3\2\2\2\u0111\u0112\7(\2\2")
        buf.write("\u0112\u0113\7(\2\2\u0113T\3\2\2\2\u0114\u0115\7~\2\2")
        buf.write("\u0115\u0116\7~\2\2\u0116V\3\2\2\2\u0117\u0118\7#\2\2")
        buf.write("\u0118X\3\2\2\2\u0119\u011a\7t\2\2\u011a\u011b\7g\2\2")
        buf.write("\u011b\u011c\7v\2\2\u011c\u011d\7w\2\2\u011d\u011e\7t")
        buf.write("\2\2\u011e\u011f\7p\2\2\u011fZ\3\2\2\2\u0120\u0121\7d")
        buf.write("\2\2\u0121\u0122\7t\2\2\u0122\u0123\7g\2\2\u0123\u0124")
        buf.write("\7c\2\2\u0124\u0125\7m\2\2\u0125\\\3\2\2\2\u0126\u0127")
        buf.write("\7e\2\2\u0127\u0128\7q\2\2\u0128\u0129\7p\2\2\u0129\u012a")
        buf.write("\7v\2\2\u012a\u012b\7k\2\2\u012b\u012c\7p\2\2\u012c\u012d")
        buf.write("\7w\2\2\u012d\u012e\7g\2\2\u012e^\3\2\2\2\u012f\u0130")
        buf.write("\7p\2\2\u0130\u0131\7k\2\2\u0131\u0132\7n\2\2\u0132`\3")
        buf.write("\2\2\2\u0133\u0134\7v\2\2\u0134\u0135\7t\2\2\u0135\u0136")
        buf.write("\7w\2\2\u0136\u013d\7g\2\2\u0137\u0138\7h\2\2\u0138\u0139")
        buf.write("\7c\2\2\u0139\u013a\7n\2\2\u013a\u013b\7u\2\2\u013b\u013d")
        buf.write("\7g\2\2\u013c\u0133\3\2\2\2\u013c\u0137\3\2\2\2\u013d")
        buf.write("b\3\2\2\2\u013e\u013f\7k\2\2\u013f\u017f\7h\2\2\u0140")
        buf.write("\u0141\7g\2\2\u0141\u0142\7n\2\2\u0142\u0143\7u\2\2\u0143")
        buf.write("\u017f\7g\2\2\u0144\u0145\7h\2\2\u0145\u0146\7q\2\2\u0146")
        buf.write("\u017f\7t\2\2\u0147\u0148\7h\2\2\u0148\u0149\7w\2\2\u0149")
        buf.write("\u014a\7p\2\2\u014a\u017f\7e\2\2\u014b\u014c\7v\2\2\u014c")
        buf.write("\u014d\7{\2\2\u014d\u014e\7r\2\2\u014e\u017f\7g\2\2\u014f")
        buf.write("\u0150\7u\2\2\u0150\u0151\7v\2\2\u0151\u0152\7t\2\2\u0152")
        buf.write("\u0153\7w\2\2\u0153\u0154\7e\2\2\u0154\u017f\7v\2\2\u0155")
        buf.write("\u0156\7k\2\2\u0156\u0157\7p\2\2\u0157\u0158\7v\2\2\u0158")
        buf.write("\u0159\7g\2\2\u0159\u015a\7t\2\2\u015a\u015b\7h\2\2\u015b")
        buf.write("\u015c\7c\2\2\u015c\u015d\7e\2\2\u015d\u017f\7g\2\2\u015e")
        buf.write("\u015f\7u\2\2\u015f\u0160\7v\2\2\u0160\u0161\7t\2\2\u0161")
        buf.write("\u0162\7k\2\2\u0162\u0163\7p\2\2\u0163\u017f\7i\2\2\u0164")
        buf.write("\u0165\7k\2\2\u0165\u0166\7p\2\2\u0166\u017f\7v\2\2\u0167")
        buf.write("\u0168\7h\2\2\u0168\u0169\7n\2\2\u0169\u016a\7q\2\2\u016a")
        buf.write("\u016b\7c\2\2\u016b\u017f\7v\2\2\u016c\u016d\7x\2\2\u016d")
        buf.write("\u016e\7c\2\2\u016e\u017f\7t\2\2\u016f\u0170\7e\2\2\u0170")
        buf.write("\u0171\7q\2\2\u0171\u0172\7p\2\2\u0172\u0173\7u\2\2\u0173")
        buf.write("\u017f\7v\2\2\u0174\u0175\7t\2\2\u0175\u0176\7c\2\2\u0176")
        buf.write("\u0177\7p\2\2\u0177\u0178\7i\2\2\u0178\u017f\7g\2\2\u0179")
        buf.write("\u017f\5Y-\2\u017a\u017f\5[.\2\u017b\u017f\5]/\2\u017c")
        buf.write("\u017f\5_\60\2\u017d\u017f\5a\61\2\u017e\u013e\3\2\2\2")
        buf.write("\u017e\u0140\3\2\2\2\u017e\u0144\3\2\2\2\u017e\u0147\3")
        buf.write("\2\2\2\u017e\u014b\3\2\2\2\u017e\u014f\3\2\2\2\u017e\u0155")
        buf.write("\3\2\2\2\u017e\u015e\3\2\2\2\u017e\u0164\3\2\2\2\u017e")
        buf.write("\u0167\3\2\2\2\u017e\u016c\3\2\2\2\u017e\u016f\3\2\2\2")
        buf.write("\u017e\u0174\3\2\2\2\u017e\u0179\3\2\2\2\u017e\u017a\3")
        buf.write("\2\2\2\u017e\u017b\3\2\2\2\u017e\u017c\3\2\2\2\u017e\u017d")
        buf.write("\3\2\2\2\u017fd\3\2\2\2\u0180\u0184\t\2\2\2\u0181\u0183")
        buf.write("\t\3\2\2\u0182\u0181\3\2\2\2\u0183\u0186\3\2\2\2\u0184")
        buf.write("\u0182\3\2\2\2\u0184\u0185\3\2\2\2\u0185f\3\2\2\2\u0186")
        buf.write("\u0184\3\2\2\2\u0187\u01a5\t\4\2\2\u0188\u0189\7?\2\2")
        buf.write("\u0189\u01a5\7?\2\2\u018a\u018b\7#\2\2\u018b\u01a5\7?")
        buf.write("\2\2\u018c\u01a5\7>\2\2\u018d\u018e\7>\2\2\u018e\u01a5")
        buf.write("\7?\2\2\u018f\u01a5\7@\2\2\u0190\u0191\7@\2\2\u0191\u01a5")
        buf.write("\7?\2\2\u0192\u0193\7(\2\2\u0193\u01a5\7(\2\2\u0194\u0195")
        buf.write("\7~\2\2\u0195\u01a5\7~\2\2\u0196\u01a5\7#\2\2\u0197\u0198")
        buf.write("\7<\2\2\u0198\u01a5\7?\2\2\u0199\u019a\7-\2\2\u019a\u01a5")
        buf.write("\7?\2\2\u019b\u019c\7/\2\2\u019c\u01a5\7?\2\2\u019d\u019e")
        buf.write("\7,\2\2\u019e\u01a5\7?\2\2\u019f\u01a0\7\61\2\2\u01a0")
        buf.write("\u01a5\7?\2\2\u01a1\u01a2\7\'\2\2\u01a2\u01a5\7?\2\2\u01a3")
        buf.write("\u01a5\t\5\2\2\u01a4\u0187\3\2\2\2\u01a4\u0188\3\2\2\2")
        buf.write("\u01a4\u018a\3\2\2\2\u01a4\u018c\3\2\2\2\u01a4\u018d\3")
        buf.write("\2\2\2\u01a4\u018f\3\2\2\2\u01a4\u0190\3\2\2\2\u01a4\u0192")
        buf.write("\3\2\2\2\u01a4\u0194\3\2\2\2\u01a4\u0196\3\2\2\2\u01a4")
        buf.write("\u0197\3\2\2\2\u01a4\u0199\3\2\2\2\u01a4\u019b\3\2\2\2")
        buf.write("\u01a4\u019d\3\2\2\2\u01a4\u019f\3\2\2\2\u01a4\u01a1\3")
        buf.write("\2\2\2\u01a4\u01a3\3\2\2\2\u01a5h\3\2\2\2\u01a6\u01c4")
        buf.write("\7\62\2\2\u01a7\u01ab\t\6\2\2\u01a8\u01aa\t\7\2\2\u01a9")
        buf.write("\u01a8\3\2\2\2\u01aa\u01ad\3\2\2\2\u01ab\u01a9\3\2\2\2")
        buf.write("\u01ab\u01ac\3\2\2\2\u01ac\u01c4\3\2\2\2\u01ad\u01ab\3")
        buf.write("\2\2\2\u01ae\u01af\7\62\2\2\u01af\u01b1\t\b\2\2\u01b0")
        buf.write("\u01b2\t\t\2\2\u01b1\u01b0\3\2\2\2\u01b2\u01b3\3\2\2\2")
        buf.write("\u01b3\u01b1\3\2\2\2\u01b3\u01b4\3\2\2\2\u01b4\u01c4\3")
        buf.write("\2\2\2\u01b5\u01b6\7\62\2\2\u01b6\u01b8\t\n\2\2\u01b7")
        buf.write("\u01b9\t\13\2\2\u01b8\u01b7\3\2\2\2\u01b9\u01ba\3\2\2")
        buf.write("\2\u01ba\u01b8\3\2\2\2\u01ba\u01bb\3\2\2\2\u01bb\u01c4")
        buf.write("\3\2\2\2\u01bc\u01bd\7\62\2\2\u01bd\u01bf\t\f\2\2\u01be")
        buf.write("\u01c0\t\r\2\2\u01bf\u01be\3\2\2\2\u01c0\u01c1\3\2\2\2")
        buf.write("\u01c1\u01bf\3\2\2\2\u01c1\u01c2\3\2\2\2\u01c2\u01c4\3")
        buf.write("\2\2\2\u01c3\u01a6\3\2\2\2\u01c3\u01a7\3\2\2\2\u01c3\u01ae")
        buf.write("\3\2\2\2\u01c3\u01b5\3\2\2\2\u01c3\u01bc\3\2\2\2\u01c4")
        buf.write("j\3\2\2\2\u01c5\u01c7\t\7\2\2\u01c6\u01c5\3\2\2\2\u01c7")
        buf.write("\u01c8\3\2\2\2\u01c8\u01c6\3\2\2\2\u01c8\u01c9\3\2\2\2")
        buf.write("\u01c9\u01ca\3\2\2\2\u01ca\u01ce\7\60\2\2\u01cb\u01cd")
        buf.write("\t\7\2\2\u01cc\u01cb\3\2\2\2\u01cd\u01d0\3\2\2\2\u01ce")
        buf.write("\u01cc\3\2\2\2\u01ce\u01cf\3\2\2\2\u01cf\u01da\3\2\2\2")
        buf.write("\u01d0\u01ce\3\2\2\2\u01d1\u01d3\t\16\2\2\u01d2\u01d4")
        buf.write("\t\17\2\2\u01d3\u01d2\3\2\2\2\u01d3\u01d4\3\2\2\2\u01d4")
        buf.write("\u01d6\3\2\2\2\u01d5\u01d7\t\7\2\2\u01d6\u01d5\3\2\2\2")
        buf.write("\u01d7\u01d8\3\2\2\2\u01d8\u01d6\3\2\2\2\u01d8\u01d9\3")
        buf.write("\2\2\2\u01d9\u01db\3\2\2\2\u01da\u01d1\3\2\2\2\u01da\u01db")
        buf.write("\3\2\2\2\u01dbl\3\2\2\2\u01dc\u01e2\7$\2\2\u01dd\u01e1")
        buf.write("\n\20\2\2\u01de\u01df\7^\2\2\u01df\u01e1\t\21\2\2\u01e0")
        buf.write("\u01dd\3\2\2\2\u01e0\u01de\3\2\2\2\u01e1\u01e4\3\2\2\2")
        buf.write("\u01e2\u01e0\3\2\2\2\u01e2\u01e3\3\2\2\2\u01e3\u01e5\3")
        buf.write("\2\2\2\u01e4\u01e2\3\2\2\2\u01e5\u01e6\7^\2\2\u01e6\u01e7")
        buf.write("\13\2\2\2\u01e7n\3\2\2\2\u01e8\u01ee\7$\2\2\u01e9\u01ed")
        buf.write("\n\22\2\2\u01ea\u01eb\7^\2\2\u01eb\u01ed\t\21\2\2\u01ec")
        buf.write("\u01e9\3\2\2\2\u01ec\u01ea\3\2\2\2\u01ed\u01f0\3\2\2\2")
        buf.write("\u01ee\u01ec\3\2\2\2\u01ee\u01ef\3\2\2\2\u01ef\u01f1\3")
        buf.write("\2\2\2\u01f0\u01ee\3\2\2\2\u01f1\u01f2\7$\2\2\u01f2p\3")
        buf.write("\2\2\2\u01f3\u01f9\7$\2\2\u01f4\u01f8\n\22\2\2\u01f5\u01f6")
        buf.write("\7^\2\2\u01f6\u01f8\t\21\2\2\u01f7\u01f4\3\2\2\2\u01f7")
        buf.write("\u01f5\3\2\2\2\u01f8\u01fb\3\2\2\2\u01f9\u01f7\3\2\2\2")
        buf.write("\u01f9\u01fa\3\2\2\2\u01fa\u01fc\3\2\2\2\u01fb\u01f9\3")
        buf.write("\2\2\2\u01fc\u01fd\b9\2\2\u01fdr\3\2\2\2\u01fe\u01ff\7")
        buf.write("}\2\2\u01fft\3\2\2\2\u0200\u0201\7\177\2\2\u0201v\3\2")
        buf.write("\2\2\u0202\u0203\t\23\2\2\u0203x\3\2\2\2\u0204\u0205\7")
        buf.write("=\2\2\u0205z\3\2\2\2\u0206\u0208\t\24\2\2\u0207\u0206")
        buf.write("\3\2\2\2\u0208\u0209\3\2\2\2\u0209\u0207\3\2\2\2\u0209")
        buf.write("\u020a\3\2\2\2\u020a\u020b\3\2\2\2\u020b\u020c\b>\3\2")
        buf.write("\u020c|\3\2\2\2\u020d\u020e\7\61\2\2\u020e\u020f\7\61")
        buf.write("\2\2\u020f\u0213\3\2\2\2\u0210\u0212\n\25\2\2\u0211\u0210")
        buf.write("\3\2\2\2\u0212\u0215\3\2\2\2\u0213\u0211\3\2\2\2\u0213")
        buf.write("\u0214\3\2\2\2\u0214\u022b\3\2\2\2\u0215\u0213\3\2\2\2")
        buf.write("\u0216\u0217\7\61\2\2\u0217\u0219\7,\2\2\u0218\u0216\3")
        buf.write("\2\2\2\u0219\u021a\3\2\2\2\u021a\u0218\3\2\2\2\u021a\u021b")
        buf.write("\3\2\2\2\u021b\u021f\3\2\2\2\u021c\u021e\13\2\2\2\u021d")
        buf.write("\u021c\3\2\2\2\u021e\u0221\3\2\2\2\u021f\u0220\3\2\2\2")
        buf.write("\u021f\u021d\3\2\2\2\u0220\u0222\3\2\2\2\u0221\u021f\3")
        buf.write("\2\2\2\u0222\u0223\7,\2\2\u0223\u022b\7\61\2\2\u0224\u0225")
        buf.write("\7,\2\2\u0225\u0227\7\61\2\2\u0226\u0224\3\2\2\2\u0227")
        buf.write("\u0228\3\2\2\2\u0228\u0226\3\2\2\2\u0228\u0229\3\2\2\2")
        buf.write("\u0229\u022b\3\2\2\2\u022a\u020d\3\2\2\2\u022a\u0218\3")
        buf.write("\2\2\2\u022a\u0226\3\2\2\2\u022b\u022c\3\2\2\2\u022c\u022d")
        buf.write("\b?\3\2\u022d~\3\2\2\2\u022e\u022f\7\f\2\2\u022f\u0080")
        buf.write("\3\2\2\2\u0230\u0231\13\2\2\2\u0231\u0082\3\2\2\2\35\2")
        buf.write("\u013c\u017e\u0184\u01a4\u01ab\u01b3\u01ba\u01c1\u01c3")
        buf.write("\u01c8\u01ce\u01d3\u01d8\u01da\u01e0\u01e2\u01ec\u01ee")
        buf.write("\u01f7\u01f9\u0209\u0213\u021a\u021f\u0228\u022a\4\39")
        buf.write("\2\b\2\2")
        return buf.getvalue()


class MiniGoLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    T__0 = 1
    T__1 = 2
    T__2 = 3
    T__3 = 4
    T__4 = 5
    T__5 = 6
    T__6 = 7
    T__7 = 8
    T__8 = 9
    T__9 = 10
    T__10 = 11
    T__11 = 12
    T__12 = 13
    T__13 = 14
    T__14 = 15
    T__15 = 16
    T__16 = 17
    T__17 = 18
    T__18 = 19
    T__19 = 20
    T__20 = 21
    T__21 = 22
    T__22 = 23
    T__23 = 24
    T__24 = 25
    T__25 = 26
    T__26 = 27
    T__27 = 28
    T__28 = 29
    T__29 = 30
    T__30 = 31
    T__31 = 32
    T__32 = 33
    T__33 = 34
    T__34 = 35
    T__35 = 36
    T__36 = 37
    T__37 = 38
    T__38 = 39
    T__39 = 40
    T__40 = 41
    T__41 = 42
    T__42 = 43
    RETURN = 44
    BREAK = 45
    CONTINUE = 46
    NIL = 47
    BOOLLIT = 48
    KEYWORD = 49
    ID = 50
    OPERATOR = 51
    INTLIT = 52
    FLOATLIT = 53
    ILLEGAL_ESCAPE = 54
    STRINGLIT = 55
    UNCLOSE_STRING = 56
    LBRACE = 57
    RBRACE = 58
    SEPARATOR = 59
    SEMI = 60
    WS = 61
    COMMENT = 62
    NEWLINE = 63
    ERROR_CHAR = 64

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'var'", "','", "'='", "'const'", "'type'", "':'", "'struct'", 
            "'interface'", "'('", "')'", "'func'", "'int'", "'float'", "'boolean'", 
            "'string'", "'['", "']'", "'_'", "':='", "'+='", "'-='", "'*='", 
            "'/='", "'%='", "'.'", "'if'", "'else'", "'for'", "'range'", 
            "'*'", "'/'", "'%'", "'+'", "'-'", "'=='", "'!='", "'<'", "'<='", 
            "'>'", "'>='", "'&&'", "'||'", "'!'", "'return'", "'break'", 
            "'continue'", "'nil'", "'{'", "'}'", "';'", "'\n'" ]

    symbolicNames = [ "<INVALID>",
            "RETURN", "BREAK", "CONTINUE", "NIL", "BOOLLIT", "KEYWORD", 
            "ID", "OPERATOR", "INTLIT", "FLOATLIT", "ILLEGAL_ESCAPE", "STRINGLIT", 
            "UNCLOSE_STRING", "LBRACE", "RBRACE", "SEPARATOR", "SEMI", "WS", 
            "COMMENT", "NEWLINE", "ERROR_CHAR" ]

    ruleNames = [ "T__0", "T__1", "T__2", "T__3", "T__4", "T__5", "T__6", 
                  "T__7", "T__8", "T__9", "T__10", "T__11", "T__12", "T__13", 
                  "T__14", "T__15", "T__16", "T__17", "T__18", "T__19", 
                  "T__20", "T__21", "T__22", "T__23", "T__24", "T__25", 
                  "T__26", "T__27", "T__28", "T__29", "T__30", "T__31", 
                  "T__32", "T__33", "T__34", "T__35", "T__36", "T__37", 
                  "T__38", "T__39", "T__40", "T__41", "T__42", "RETURN", 
                  "BREAK", "CONTINUE", "NIL", "BOOLLIT", "KEYWORD", "ID", 
                  "OPERATOR", "INTLIT", "FLOATLIT", "ILLEGAL_ESCAPE", "STRINGLIT", 
                  "UNCLOSE_STRING", "LBRACE", "RBRACE", "SEPARATOR", "SEMI", 
                  "WS", "COMMENT", "NEWLINE", "ERROR_CHAR" ]

    grammarFileName = "MiniGo.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


    def emit(self):
        tk = self.type

        if hasattr(self, 'lastTokenType'): 
            if self.type == self.NEWLINE:
                if self.lastTokenType in {self.ID, self.INTLIT, self.FLOATLIT, self.STRINGLIT,  self.RBRACE, self.BOOLLIT, self.NIL, self.BREAK, self.CONTINUE, self.RETURN}:
                    self.type = self.SEMI
                    self.text = ';'
                else:            
                    index = self._input.index
                    self._input.seek(index) 
                    return self.nextToken()  

        if self.type == self.NEWLINE: 
            index = self._input.index
            self._input.seek(index) 
            return self.nextToken()  

        self.lastTokenType = self.type  

        if tk == self.UNCLOSE_STRING:       
            result = super().emit();
            raise UncloseString(result.text);
        elif tk == self.ILLEGAL_ESCAPE:
            result = super().emit();
            raise IllegalEscape(result.text);
        elif tk == self.ERROR_CHAR:
            result = super().emit();
            raise ErrorToken(result.text); 
        else:
            return super().emit();


    def action(self, localctx:RuleContext, ruleIndex:int, actionIndex:int):
        if self._actions is None:
            actions = dict()
            actions[55] = self.UNCLOSE_STRING_action 
            self._actions = actions
        action = self._actions.get(ruleIndex, None)
        if action is not None:
            action(localctx, actionIndex)
        else:
            raise Exception("No registered action for:" + str(ruleIndex))


    def UNCLOSE_STRING_action(self, localctx:RuleContext , actionIndex:int):
        if actionIndex == 0:
            raise UncloseString(self.text)
     


