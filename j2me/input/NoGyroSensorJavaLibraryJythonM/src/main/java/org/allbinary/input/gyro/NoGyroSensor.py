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
# package org.allbinary.input.gyro

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.AllBinarySensorListener import AllBinarySensorListener
from ab.org.allbinary.input.gyro.AllBinaryOrientationSensor import AllBinaryOrientationSensor


@java_inherited_overloads
class NoGyroSensor(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryOrientationSensor, AllBinarySensorListener))
    

    def __init__(self):
        super(NoGyroSensor, self).__init__()
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
    

    # throws Exception
    def getOrientation(self):
        from ab.org.allbinary.logic.math.Orientation import Orientation
        return Orientation.NONE
    

    def onSensorChange(self):
        pass
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.Orientation import Orientation


