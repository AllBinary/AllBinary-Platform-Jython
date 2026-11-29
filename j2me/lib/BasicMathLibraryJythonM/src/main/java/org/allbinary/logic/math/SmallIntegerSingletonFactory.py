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
# package org.allbinary.logic.math

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SmallIntegerSingletonFactory(object):
    instance = None

    def _init_fields(self):
        self.NEGATIVE_MAX = 500
        self.POSITIVE_MAX = 0x2D1
        self.INTEGER_ARRAY = [None] * (self.NEGATIVE_MAX + self.POSITIVE_MAX)
        self.STRING_ARRAY = [None] * (self.NEGATIVE_MAX + self.POSITIVE_MAX)
        self.MIN = 0
        self.lastMin = 0
        self.lastNegativeMin = 0
    

    @staticmethod
    def getInstance():
        return SmallIntegerSingletonFactory.instance
    

    def getMin(self):
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        minAllowed = self.getMinAllowed()
        if self.MIN <= minAllowed:
            if java_predicate(J2MEUtil, "isJ2ME"):
                pass
            elif java_predicate(AndroidUtil, "isAndroid"):
                logUtil = LogUtil.getInstance()
                logUtil.putF(unicode(StringMaker().append("Android InputFactory was initialized before GameMidlet: ").appendint(self.MIN)), self, "getMin")
                self.initWithRange(0x291, 6)
            else:
                logUtil = LogUtil.getInstance()
                logUtil.putF(unicode(StringMaker().append("InputFactory was initialized before GameMidlet or KeyFactoryInitializer - Currently this is occurs on JS build by TouchMotionGestureFactory constructor: ").appendint(self.MIN)), self, "getMin")
                self.initWithRange(0x2D0, 6)
        if self.MIN <= minAllowed:
            logUtil = LogUtil.getInstance()
            logUtil.put("This means you loaded the InputFactory before determining the platform input size requirements.", self, "getMin", Exception())
        return self.MIN
    

    def getMinAllowed(self):
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        if java_predicate(J2MEUtil, "isJ2ME"):
            return 0
        else:
            if java_predicate(AndroidUtil, "isAndroid"):
                return 0x101
            else:
                return 23
    

    def initWithRange(self, value, negativeValue):
        for index in range(value - 1, self.lastMin - 1, -1):
            self.INTEGER_ARRAY[index + self.NEGATIVE_MAX] = int(index)
        for index in range(negativeValue - 1, self.lastNegativeMin - 1, -1):
            self.INTEGER_ARRAY[index] = int(-index)
        if self.lastMin < value:
            self.lastMin = value
            self.MIN = value
        if self.lastNegativeMin < negativeValue:
            self.lastNegativeMin = negativeValue
    

    def init(self):
        if self.lastMin < self.POSITIVE_MAX or self.lastNegativeMin < self.NEGATIVE_MAX:
            for index in range(self.POSITIVE_MAX - 1, self.lastMin - 1, -1):
                self.INTEGER_ARRAY[index + self.NEGATIVE_MAX] = int(index)
            for index in range(self.NEGATIVE_MAX - 1, self.lastNegativeMin - 1, -1):
                self.INTEGER_ARRAY[index] = int(-index)
            self.lastMin = self.POSITIVE_MAX
            self.MIN = self.lastMin
            self.lastNegativeMin = self.NEGATIVE_MAX
    

    def __init__(self):
        SmallIntegerSingletonFactory._init_fields(self)
        self.initWithRange(23, 0)
    

    def getAt(self, index):
        return self.INTEGER_ARRAY[index + self.NEGATIVE_MAX]
    

    def getAtNoThrow(self, index):
        if index + self.NEGATIVE_MAX > len(self.INTEGER_ARRAY) - 1:
            return self.INTEGER_ARRAY[-1 + self.NEGATIVE_MAX]
        return self.INTEGER_ARRAY[index + self.NEGATIVE_MAX]
    

    def createInstance(self, index):
        integer = self.getAt(index)
        if integer is None:
            integer = int(index)
        return integer
    

    def getString(self, index):
        i = index + self.NEGATIVE_MAX
        if self.STRING_ARRAY[i] is None:
            self.STRING_ARRAY[i] = unicode(self.INTEGER_ARRAY[i])
        return self.STRING_ARRAY[i]
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


def _SmallIntegerSingletonFactory_instance():
    return SmallIntegerSingletonFactory()

lazy_static(SmallIntegerSingletonFactory, "instance", _SmallIntegerSingletonFactory_instance)

