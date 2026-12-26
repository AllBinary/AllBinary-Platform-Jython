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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.input.gyro.SensorGameUpdateProcessor import SensorGameUpdateProcessor


@java_inherited_overloads
class SingleSensorGameUpdateProcessor(SensorGameUpdateProcessor):
    def _java_defaults(self):
        vars(self).setdefault("accelerometerSensorUpdateProcessor", None)
        vars(self).setdefault("gyroSensorUpdateProcessor", None)

    def _init_fields(self):
        self.accelerometerSensorUpdateProcessor = AccelerometerSensorUpdateProcessor()
        self.gyroSensorUpdateProcessor = GyroSensorUpdateProcessor()

    def __init__(self):
        SingleSensorGameUpdateProcessor._java_defaults(self)
        super(SingleSensorGameUpdateProcessor, self).__init__()
        SingleSensorGameUpdateProcessor._init_fields(self)
    

    # throws Exception
    @java_hints(anyType="object")
    def process(self, anyType):
        self.setNoSensors()
    

    # throws Exception
    @java_hints(anyType="object")
    def sendNotifications(self, anyType):
        pass
# from org.allbinary.canvas.Processor import Processor
from ab.org.allbinary.input.gyro.AccelerometerSensorUpdateProcessor import AccelerometerSensorUpdateProcessor
from ab.org.allbinary.input.gyro.GyroSensorUpdateProcessor import GyroSensorUpdateProcessor


