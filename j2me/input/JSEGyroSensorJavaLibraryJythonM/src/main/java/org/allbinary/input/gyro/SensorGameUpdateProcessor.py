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



class SensorGameUpdateProcessor(object):

    def _init_fields(self):
        if "inputSensor" not in vars(self): self.inputSensor = None

    def __init__(self):
        SensorGameUpdateProcessor._init_fields(self)
    

    def setInputSensor(self, inputSensor):
        from ab.org.allbinary.input.AllBinarySensor import AllBinarySensor
        self.inputSensor = inputSensor
    

    def getInputSensor(self):
        from ab.org.allbinary.input.AllBinarySensor import AllBinarySensor
        return self.inputSensor
    

    # throws Exception
    def process(self, anyType):
        pass
    

    # throws Exception
    def sendNotifications(self, anyType):
        pass
    

    def isAnySensor(self):
        from ab.org.allbinary.input.NoAllBinarySensor import NoAllBinarySensor
        if self.inputSensor == NoAllBinarySensor.getInstance():
            return False
        else:
            return True
    

    def setNoSensors(self):
        from ab.org.allbinary.input.gyro.GyroSensorFactory import GyroSensorFactory
        from ab.org.allbinary.game.input.motion.action.NoCompleteMotionGestureInputEventListener import NoCompleteMotionGestureInputEventListener
        from ab.org.allbinary.input.NoAllBinarySensor import NoAllBinarySensor
        from ab.org.allbinary.input.accelerometer.AccelerometerSensorFactory import AccelerometerSensorFactory
        GyroSensorFactory.getInstance().setCompleteMotionGestureInputEventListener(NoCompleteMotionGestureInputEventListener.getInstance())
        AccelerometerSensorFactory.getInstance().setCompleteMotionGestureInputEventListener(NoCompleteMotionGestureInputEventListener.getInstance())
        self.setInputSensor(NoAllBinarySensor.getInstance())
# from org.allbinary.game.input.motion.action.NoCompleteMotionGestureInputEventListener import NoCompleteMotionGestureInputEventListener
# from org.allbinary.input.AllBinarySensor import AllBinarySensor
# from org.allbinary.input.NoAllBinarySensor import NoAllBinarySensor
# from org.allbinary.input.accelerometer.AccelerometerSensorFactory import AccelerometerSensorFactory


