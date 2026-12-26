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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InputFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.KEY_CODE_LABEL = "KeyCode: "
        self.DEVICE_ID_LABEL = "DeviceId: "
        self.MAX = SmallIntegerSingletonFactory.getInstance().getMin()
        self.inputIntegerArray = [None] * (self.MAX)
        self.NO_INPUT = Input(0, self.commonStrings.UNKNOWN)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if InputFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            InputFactory.instance = InputFactory()
        return InputFactory.instance
    

    def __init__(self):
        InputFactory._init_fields(self)
        size = len(self.inputIntegerArray)
        for index in range(0, size):
            self.inputIntegerArray[index] = self.NO_INPUT
    

    @java_hints(id="int", input="Input")
    def add(self, id, input):
        self.inputIntegerArray[id] = input
    

    @java_hints(id="int")
    def getInstanceById(self, id):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if id < 0:
            id = (_jw if [_jw for _jw in (-id,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if id > len(self.inputIntegerArray):
            self.logUtil.putF(unicode(StringMaker().append("Warning id: ").appendint(id)), self, self.commonStrings.GET_INSTANCE)
            return self.NO_INPUT
        return self.inputIntegerArray[id]
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.game.input.Input import Input


def _InputFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(InputFactory, "instance", _InputFactory_instance)

