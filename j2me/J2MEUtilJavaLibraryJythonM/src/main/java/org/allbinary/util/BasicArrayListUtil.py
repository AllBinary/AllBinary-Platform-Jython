# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.util

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicArrayListUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        self.NULL_ARRAY_OF_ARRAY = [[None] * (0) for _ in range(0)]
        self.myRandomFactory = MyRandomFactory.getInstance()
        self.immutableInstance = ImmutableBasicArrayList("Immutable", 0)

    def __init__(self):
        BasicArrayListUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return BasicArrayListUtil.instance
    

    @java_hints(list_="BasicArrayList")
    def getRandom(self, list_):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        i_random = self.getRandomIndex(list_)
        return list_.objectArray[i_random]
    

    @java_hints(list_="BasicArrayList")
    def getRandomIndex(self, list_):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.myRandomFactory.getAbsoluteNextInt(list_.size())
    

    @java_hints(list_="BasicArrayList")
    def reverse(self, list_):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        lastMinusOneIndex = (_jw if [_jw for _jw in (list_.size() - 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        temp = None
        size = java_idiv(lastMinusOneIndex, 2)
        secondSwapIndex = 0
        for index in range(0, size + 1):
            secondSwapIndex = (_jw if [_jw for _jw in (lastMinusOneIndex - index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            temp = list_.removeAt(index)
            list_.addAt(index, list_.removeAt(secondSwapIndex))
            list_.addAt((_jw if [_jw for _jw in (secondSwapIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), temp)
    

    @java_hints(list_="BasicArrayList")
    def log(self, list_):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.jsinterop.annotations.JsMethod import JsMethod
        S_LABEL = " s: "
        size = list_.size()
        stringBuffer = StringMaker()
        stringBuffer.append(CommonLabels.getInstance().TOTAL_LABEL)
        stringBuffer.appendint(size)
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            usedList = list_.objectArray[index]
            stringBuffer.append(S_LABEL)
            stringBuffer.appendint(usedList.size())
        return unicode(stringBuffer)
    

    def getImmutableInstance(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.immutableInstance
    

    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.jsinterop.annotations.JsMethod import JsMethod
        commonPhoneStrings = CommonPhoneStrings.getInstance()
        list_ = BasicArrayListD()
        list_.add(commonPhoneStrings.ONE)
        list_.add(commonPhoneStrings.TWO)
        list_.add(commonPhoneStrings.THREE)
        list_.add(commonPhoneStrings.FOUR)
        list_.add(commonPhoneStrings.FIVE)
        list_.add(commonPhoneStrings.SIX)
        list_.add(commonPhoneStrings.SEVEN)
        list_.add(commonPhoneStrings.EIGHT)
        list_.add(commonPhoneStrings.NINE)
        BasicArrayListUtil.getInstance().reverse(list_)
        print((_js if [_js for _js in (unicode(list_),)][0] is not None else "null"))
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsProperty import JsProperty
from ab.org.allbinary.util.ImmutableBasicArrayList import ImmutableBasicArrayList


def _BasicArrayListUtil_instance():
    return BasicArrayListUtil()

lazy_static(BasicArrayListUtil, "instance", _BasicArrayListUtil_instance)

