# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.util

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ArrayUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        self.mathUtil = MathUtil.getInstance()

    def __init__(self):
        ArrayUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return ArrayUtil.instance
    

    def copyOf(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.copyOfType(original, newLength, type(original))
    

    def copyOfType(self, original, newLength, newType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [None] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    def copyOfbyte(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    def copyOfshort(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    def copyOfint(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    def copyOflong(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    def copyOfchar(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = ['\0'] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    def copyOffloat(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0.0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    def copyOfdouble(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0.0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    def copyOfboolean(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [False] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    def reverse(self, intArray):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        length = len(intArray) - 1
        temp = 0
        size = int(length / 2)
        for index in range(0, size + 1):
            temp = intArray[index]
            intArray[index] = intArray[length - index]
            intArray[length - index] = temp
    

    def flip(self, intArray, width, height):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        length = height - 1
        temp = 0
        index = 0
        rowIndex = 0
        for y in range(0, int(length / 2) + 1):
            for x in range(0, width):
                rowIndex = ((length - y) * width)
                index = x + (y * width)
                temp = intArray[index]
                intArray[index] = intArray[rowIndex + x]
                intArray[rowIndex + x] = temp
    

    def toStringFromTwoDimensionaArray(self, twoDimensionalIntArray):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.jsinterop.annotations.JsMethod import JsMethod
        stringBuffer = StringMaker()
        commonSeps = CommonSeps.getInstance()
        endIndex = len(twoDimensionalIntArray)
        endIndex2 = len(twoDimensionalIntArray[0])
        for index in range(0, endIndex):
            stringBuffer.append(commonSeps.BRACE_OPEN)
            for index2 in range(0, endIndex2):
                stringBuffer.appendint(int(twoDimensionalIntArray[index][index2]))
                stringBuffer.append(commonSeps.COMMA_SEP)
            stringBuffer.append(commonSeps.BRACE_CLOSE)
            stringBuffer.append(commonSeps.NEW_LINE)
        return unicode(stringBuffer)
    

    def toStringFromObjectArray(self, objectArray):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.jsinterop.annotations.JsMethod import JsMethod
        stringBuffer = StringMaker()
        commonSeps = CommonSeps.getInstance()
        for index in range(0, len(objectArray)):
            stringBuffer.append(StringUtil.getInstance().toString(objectArray[index]))
            stringBuffer.append(commonSeps.COMMA_SEP)
        return unicode(stringBuffer)
    

    def toStringFromByteArray(self, byteArray):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.jsinterop.annotations.JsMethod import JsMethod
        stringBuffer = StringMaker()
        commonSeps = CommonSeps.getInstance()
        for index in range(0, len(byteArray)):
            stringBuffer.appendbyte(byteArray[index])
            stringBuffer.append(commonSeps.COMMA_SEP)
        return unicode(stringBuffer)
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.math.MathUtil import MathUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from jsinterop.annotations.JsMethod import JsMethod


def _ArrayUtil_instance():
    return ArrayUtil()

lazy_static(ArrayUtil, "instance", _ArrayUtil_instance)

