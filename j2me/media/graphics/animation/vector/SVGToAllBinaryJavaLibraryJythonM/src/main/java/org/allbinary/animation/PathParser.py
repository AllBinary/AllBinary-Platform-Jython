# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.StringBuffer import StringBuffer


class PathParser(object):
    

    @staticmethod
    @java_hints(d="str")
    def tokenize(d):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        tokens = BasicArrayListD()
        sb = StringBuffer()
        i = 0
        while i < len(d):
            c = d[i]
            if c == ' ' or c == ',' or c == '\t' or c == '\n' or c == '\r':
                if sb.length() > 0:
                    tokens.add(unicode(sb))
                    sb.setLength(0)
            elif c == 'M' or c == 'm' or c == 'L' or c == 'l' or c == 'V' or c == 'v' or c == 'C' or c == 'c' or c == 'Z' or c == 'z':
                if sb.length() > 0:
                    tokens.add(unicode(sb))
                    sb.setLength(0)
                tokens.add(java_str(c))
            else:
                sb.append(c)
            i += 1
        if sb.length() > 0:
            tokens.add(unicode(sb))
        res = [None] * (tokens.size())
        tokens.toArrayType(res)
        return res
    

    @staticmethod
    @java_hints(d="str", outX="list[int]", outY="list[int]", maxPoints="int")
    def parsePath(d, outX, outY, maxPoints):
        from ab.org.allbinary.animation.FixedPoint import FixedPoint
        from ab.org.allbinary.animation.PGUtil import PGUtil
        tokens = PathParser.tokenize(d)
        count = [0]
        fixedPoint = FixedPoint.getInstance()
        curX = 0
        curY = 0
        startX = 0
        startY = 0
        idx = 0
        while idx < len(tokens):
            tok = tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]
            cmd = tok[0]
            if cmd == 'M' or cmd == 'm':
                x = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                y = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                if cmd == 'm':
                    x = (_jw if [_jw for _jw in (x + curX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    y = (_jw if [_jw for _jw in (y + curY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                curX = x
                curY = y
                startX = x
                startY = y
                outX[count[0]] = curX
                outY[count[0]] = curY
                count[0] = count[0] + 1 if count[0] != 2147483647 else -2147483648
            elif cmd == 'L' or cmd == 'l':
                x = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                y = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                if cmd == 'l':
                    x = (_jw if [_jw for _jw in (x + curX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    y = (_jw if [_jw for _jw in (y + curY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                curX = x
                curY = y
                outX[count[0]] = curX
                outY[count[0]] = curY
                count[0] = count[0] + 1 if count[0] != 2147483647 else -2147483648
            elif cmd == 'V' or cmd == 'v':
                y = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                if cmd == 'v':
                    y = (_jw if [_jw for _jw in (y + curY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                curY = y
                outX[count[0]] = curX
                outY[count[0]] = curY
                count[0] = count[0] + 1 if count[0] != 2147483647 else -2147483648
            elif cmd == 'C' or cmd == 'c':
                x1 = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                y1 = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                x2 = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                y2 = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                x3 = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                y3 = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                if cmd == 'c':
                    x1 = (_jw if [_jw for _jw in (x1 + curX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    y1 = (_jw if [_jw for _jw in (y1 + curY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    x2 = (_jw if [_jw for _jw in (x2 + curX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    y2 = (_jw if [_jw for _jw in (y2 + curY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    x3 = (_jw if [_jw for _jw in (x3 + curX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    y3 = (_jw if [_jw for _jw in (y3 + curY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                PGUtil.getInstance().flattenCubicBezier(curX, curY, x1, y1, x2, y2, x3, y3, outX, outY, count, maxPoints)
                curX = x3
                curY = y3
            elif cmd == 'Z' or cmd == 'z':
                curX = startX
                curY = startY
                outX[count[0]] = curX
                outY[count[0]] = curY
                count[0] = count[0] + 1 if count[0] != 2147483647 else -2147483648
            while idx < len(tokens) and not (PathParser.isCommand(tokens[idx])):
                if cmd == 'M' or cmd == 'm' or cmd == 'L' or cmd == 'l':
                    x = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                    y = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                    if cmd == 'm' or cmd == 'l':
                        x = (_jw if [_jw for _jw in (x + curX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                        y = (_jw if [_jw for _jw in (y + curY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    curX = x
                    curY = y
                    outX[count[0]] = curX
                    outY[count[0]] = curY
                    count[0] = count[0] + 1 if count[0] != 2147483647 else -2147483648
                elif cmd == 'V' or cmd == 'v':
                    y = (getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(tokens[([idx for idx in (idx + 1,)][0] - 1 if idx < 1073741823 else ([idx for idx in (idx + 1,)][0] - 1 if idx != 2147483647 else [idx for idx in (-2147483648,)][0] + 4294967295))]))
                    if cmd == 'v':
                        y = (_jw if [_jw for _jw in (y + curY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    curY = y
                    outX[count[0]] = curX
                    outY[count[0]] = curY
                    count[0] = count[0] + 1 if count[0] != 2147483647 else -2147483648
        return count[0]
    

    @staticmethod
    @java_hints(tok="str")
    def isCommand(tok):
        c = tok[0]
        return "MmLlVvCcZz".find(c) >= 0
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil


