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
# package org.allbinary.game.rand

from __future__ import absolute_import, division, print_function, unicode_literals

import random
import time
from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


#Do not use in client code for money related things.
class MyRandomFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        self.mathUtil = MathUtil.getInstance()
        if "rand" not in vars(self): self.rand = None
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return MyRandomFactory.instance
    

    def __init__(self):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        MyRandomFactory._init_fields(self)
        self.rand = random.Random(int(time.time() * 1000))
    

    def setSeed(self, seed):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.rand = random.Random(seed)
    

    def getNextInt(self, range):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        div = (java_divide(2147483647, range)) + 1
        return int((java_divide(self.rand.randint(-2147483648, 2147483647), div)))
    

    def getAbsoluteNextInt(self, range):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.mathUtil.abs(self.getNextInt(range))
    

    def getAbsoluteNextIntAllowZero(self, range):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if range == 0:
            return 0
        else:
            return self.mathUtil.abs(self.getNextInt(range))
    

    def shuffle(self, intArray):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.shuffleTotal(intArray, len(intArray) * 7)
    

    def shuffleTotal(self, intArray, shuffleTotal):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        size = len(intArray)
        randomIndex = 0
        randomIndex2 = 0
        value = 0
        for index in range(0, shuffleTotal):
            randomIndex = self.getAbsoluteNextIntAllowZero(size)
            randomIndex2 = self.getAbsoluteNextIntAllowZero(size)
            value = intArray[randomIndex]
            intArray[randomIndex] = intArray[randomIndex2]
            intArray[randomIndex2] = value
    

    def shuffle2(self, intArray, intArray2):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.shuffle2Total(intArray, intArray2, len(intArray) * 7)
    

    def shuffle2Total(self, intArray, intArray2, shuffleTotal):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        size = len(intArray)
        randomIndex = 0
        randomIndex2 = 0
        value = 0
        value2 = 0
        for index in range(0, shuffleTotal):
            randomIndex = self.getAbsoluteNextIntAllowZero(size)
            randomIndex2 = self.getAbsoluteNextIntAllowZero(size)
            value = intArray[randomIndex]
            value2 = intArray2[randomIndex]
            intArray[randomIndex] = intArray[randomIndex2]
            intArray[randomIndex2] = value
            intArray2[randomIndex] = intArray2[randomIndex2]
            intArray2[randomIndex2] = value2
    

    @staticmethod
    def main(args):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        randomFactory = MyRandomFactory.getInstance()
        stringBuilder = StringMaker()
        commonSeps = CommonSeps.getInstance()
        size2 = 100
        for index in range(0, size2):
            stringBuilder.appendint(int(randomFactory.getAbsoluteNextInt(3))).append(commonSeps.COMMA)
        print(unicode(stringBuilder))
        stringBuilder.delete(0, stringBuilder.length())
        intArray = [0] * (52)
        intArray2 = [0] * (52)
        size = len(intArray)
        for index in range(0, size):
            intArray[index] = index
            intArray2[index] = index
        randomFactory.shuffle2(intArray, intArray2)
        for index in range(0, size):
            stringBuilder.appendint(intArray[index]).append(commonSeps.COMMA)
        print(unicode(stringBuilder))
        stringBuilder.delete(0, stringBuilder.length())
        for index in range(0, size):
            stringBuilder.appendint(intArray2[index]).append(commonSeps.COMMA)
        print(unicode(stringBuilder))
        found = False
        for index in range(0, size):
            found = False
            for index2 in range(0, size):
                if intArray[index2] == index:
                    found = True
            if not (found):
                raise RuntimeError()
# from java.util.Random import Random
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from org.allbinary.logic.math.MathUtil import MathUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


def _MyRandomFactory_instance():
    return MyRandomFactory()

lazy_static(MyRandomFactory, "instance", _MyRandomFactory_instance)

