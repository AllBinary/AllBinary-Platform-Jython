# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.util

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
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
    

    @java_hints(original="list[object]", newLength="int")
    def copyOf(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.copyOfType(original, newLength, type(original))
    

    @java_hints(original="list[object]", newLength="int", newType="type")
    def copyOfType(self, original, newLength, newType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [None] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    @java_hints(original="list[int]", newLength="int")
    def copyOfbyte(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    @java_hints(original="list[int]", newLength="int")
    def copyOfshort(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    @java_hints(original="list[int]", newLength="int")
    def copyOfint(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    @java_hints(original="list[int]", newLength="int")
    def copyOflong(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    @java_hints(original="list[str]", newLength="int")
    def copyOfchar(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = ['\0'] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    @java_hints(original="list[float]", newLength="int")
    def copyOffloat(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0.0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    @java_hints(original="list[float]", newLength="int")
    def copyOfdouble(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [0.0] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    @java_hints(original="list[bool]", newLength="int")
    def copyOfboolean(self, original, newLength):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        copy = [False] * (newLength)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(original, 0, copy, 0, self.mathUtil.min(len(original), newLength))
        return copy
    

    @java_hints(intArray="list[int]")
    def reverse(self, intArray):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        length = (_jw if [_jw for _jw in (len(intArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        temp = 0
        size = java_idiv(length, 2)
        for index in range(0, size + 1):
            temp = intArray[index]
            intArray[index] = intArray[length - index]
            intArray[length - index] = temp
    

    @java_hints(intArray="list[int]", width="int", height="int")
    def flip(self, intArray, width, height):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        length = (_jw if [_jw for _jw in (height - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        temp = 0
        index = 0
        rowIndex = 0
        for y in range(0, java_idiv(length, 2) + 1):
            for x in range(0, width):
                rowIndex = ((_jw if [_jw for _jw in ((length - y) * width,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                index = (_jw if [_jw for _jw in (x + (y * width),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                temp = intArray[index]
                intArray[index] = intArray[rowIndex + x]
                intArray[rowIndex + x] = temp
    

    @java_hints(twoDimensionalIntArray="list[list[int]]")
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
                stringBuffer.appendint(twoDimensionalIntArray[index][index2])
                stringBuffer.append(commonSeps.COMMA_SEP)
            stringBuffer.append(commonSeps.BRACE_CLOSE)
            stringBuffer.append(commonSeps.NEW_LINE)
        return unicode(stringBuffer)
    

    @java_hints(objectArray="list[object]")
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
    

    @java_hints(byteArray="list[int]")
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

