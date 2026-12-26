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
# package org.allbinary.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.AllBinarySensorListener import AllBinarySensorListener


class AllBinarySensor(AllBinarySensorListener):
    NULL_ALLBINARY_SENSOR = None
    max = 100

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
    

    def __init__(self):
        AllBinarySensor._init_fields(self)
    

    def init(self):
        pass
    

    # throws Exception
    def update(self):
        pass
    

    @staticmethod
    @java_hints(max="int")
    def setMax(max):
        AllBinarySensor.max = max
    

    @staticmethod
    def getMax():
        return AllBinarySensor.max
    

    def getId(self):
        return AllBinarySensor.getMax()
    

    def shutdown(self):
        self.logUtil.putF(self.commonStrings.START, self, "shutdown")
    

    def onSensorChange(self):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log(self.commonStrings.NOT_IMPLEMENTED, self)
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _AllBinarySensor_NULL_ALLBINARY_SENSOR():
    return AllBinarySensor()

lazy_static(AllBinarySensor, "NULL_ALLBINARY_SENSOR", _AllBinarySensor_NULL_ALLBINARY_SENSOR)

