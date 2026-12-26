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
# package org.allbinary.game.configuration.feature

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SensorFeatureFactory(object):
    instance = None

    def _init_fields(self):
        self.NO_ORIENTATION = SensorFeature("No Orientation")
        self.ORIENTATION_SENSORS = SensorFeature("Orientation Sensors")
        self.SIMULATED_ORIENTATION_SENSORS = SensorFeature("Simulated Orientation Sensors")
        self.YAW = SensorFeature("Yaw")
        self.YAW_MINUS_RIGHT_PLUS_LEFT = SensorFeature("Yaw -Right +Left")
        self.YAW_MINUS_LEFT_PLUS_RIGHT = SensorFeature("Yaw -Left +Right ")
        self.PITCH = SensorFeature("Pitch")
        self.ROLL = SensorFeature("Roll")
    

    @staticmethod
    def getInstance():
        return SensorFeatureFactory.instance
    

    def __init__(self):
        SensorFeatureFactory._init_fields(self)
from ab.org.allbinary.game.configuration.feature.SensorFeature import SensorFeature


def _SensorFeatureFactory_instance():
    return SensorFeatureFactory()

lazy_static(SensorFeatureFactory, "instance", _SensorFeatureFactory_instance)

