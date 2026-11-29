# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.StringBuffer import StringBuffer


class PathParser(object):
    

    @staticmethod
    def tokenize(d):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        tokens = BasicArrayListD()
        sb = StringBuffer()
        for i in range(0, len(d)):
            c = d[i]
            if c == ' ' or c == ',' or c == '\t' or c == '\n' or c == '\r':
                if sb.length() > 0:
                    tokens.add(unicode(sb))
                    sb.setLength(0)
            elif c == 'M' or c == 'm' or c == 'L' or c == 'l' or c == 'V' or c == 'v' or c == 'C' or c == 'c' or c == 'Z' or c == 'z':
                if sb.length() > 0:
                    tokens.add(unicode(sb))
                    sb.setLength(0)
                tokens.add(unicode(c))
            else:
                sb.append(c)
        if sb.length() > 0:
            tokens.add(unicode(sb))
        res = [None] * (tokens.size())
        tokens.toArrayType(res)
        return res
    

    @staticmethod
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
            idx = idx + 1
            tok = tokens[(idx - 1)]
            cmd = tok[0]
            if cmd == 'M' or cmd == 'm':
                idx = idx + 1
                x = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                idx = idx + 1
                y = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                if cmd == 'm':
                    x += curX
                    y += curY
                curX = x
                curY = y
                startX = x
                startY = y
                outX[count[0]] = curX
                outY[count[0]] = curY
                count[0] += 1
            elif cmd == 'L' or cmd == 'l':
                idx = idx + 1
                x = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                idx = idx + 1
                y = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                if cmd == 'l':
                    x += curX
                    y += curY
                curX = x
                curY = y
                outX[count[0]] = curX
                outY[count[0]] = curY
                count[0] += 1
            elif cmd == 'V' or cmd == 'v':
                idx = idx + 1
                y = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                if cmd == 'v':
                    y += curY
                curY = y
                outX[count[0]] = curX
                outY[count[0]] = curY
                count[0] += 1
            elif cmd == 'C' or cmd == 'c':
                idx = idx + 1
                x1 = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                idx = idx + 1
                y1 = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                idx = idx + 1
                x2 = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                idx = idx + 1
                y2 = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                idx = idx + 1
                x3 = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                idx = idx + 1
                y3 = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                if cmd == 'c':
                    x1 += curX
                    y1 += curY
                    x2 += curX
                    y2 += curY
                    x3 += curX
                    y3 += curY
                PGUtil.getInstance().flattenCubicBezier(curX, curY, x1, y1, x2, y2, x3, y3, outX, outY, count, maxPoints)
                curX = x3
                curY = y3
            elif cmd == 'Z' or cmd == 'z':
                curX = startX
                curY = startY
                outX[count[0]] = curX
                outY[count[0]] = curY
                count[0] += 1
            while idx < len(tokens) and not (PathParser.isCommand(tokens[idx])):
                if cmd == 'M' or cmd == 'm' or cmd == 'L' or cmd == 'l':
                    idx = idx + 1
                    x = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                    idx = idx + 1
                    y = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                    if cmd == 'm' or cmd == 'l':
                        x += curX
                        y += curY
                    curX = x
                    curY = y
                    outX[count[0]] = curX
                    outY[count[0]] = curY
                    count[0] += 1
                elif cmd == 'V' or cmd == 'v':
                    idx = idx + 1
                    y = fixedPoint.toFixed(float(tokens[(idx - 1)]))
                    if cmd == 'v':
                        y += curY
                    curY = y
                    outX[count[0]] = curX
                    outY[count[0]] = curY
                    count[0] += 1
        return count[0]
    

    @staticmethod
    def isCommand(tok):
        c = tok[0]
        return "MmLlVvCcZz".find(c) >= 0
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil


