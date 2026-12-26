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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class OrientationToGameKeyEvent(object):

    def _init_fields(self):
        if "allBinaryGyroSensor" not in vars(self): self.allBinaryGyroSensor = None
        self.MIN = 15
    

    def __init__(self):
        from ab.org.allbinary.input.gyro.NoGyroSensor import NoGyroSensor
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.SensorFeatureFactory import SensorFeatureFactory
        OrientationToGameKeyEvent._init_fields(self)
        if Features.getInstance().isFeature(SensorFeatureFactory.getInstance().NO_ORIENTATION):
            self.allBinaryGyroSensor = NoGyroSensor()
        else:
            raise Exception("Not Such Feature")
    

    @java_hints(allBinaryGyroSensor="AllBinaryOrientationSensor")
    def setAllBinaryGyroSensor(self, allBinaryGyroSensor):
        self.allBinaryGyroSensor = allBinaryGyroSensor
    

    def getAllBinaryGyroSensor(self):
        return self.allBinaryGyroSensor
    

    # throws Exception
    def process(self):
        pass
    

    # throws Exception
    @java_hints(orientation="Orientation", yaw="int", pitch="int", roll="int")
    def updateGameKeyEvents(self, orientation, yaw, pitch, roll):
        from ab.org.allbinary.logic.math.Orientation import Orientation
        pass
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.SensorFeatureFactory import SensorFeatureFactory
# from org.allbinary.logic.math.Orientation import Orientation


