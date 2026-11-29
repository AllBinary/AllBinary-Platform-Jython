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
# package org.allbinary.input.accelerometer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AccelerometerSensorFactory(object):
    allBinaryAccelerometerSensor = None
    

    # throws Exception
    @staticmethod
    def init():
        from ab.org.allbinary.input.accelerometer.NoAccelerometerSensor import NoAccelerometerSensor
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.SensorFeatureFactory import SensorFeatureFactory
        features = Features.getInstance()
        sensorFeatureFactory = SensorFeatureFactory.getInstance()
        if features.isFeature(sensorFeatureFactory.ORIENTATION_SENSORS):
            raise Exception("No Orientation Sensors")
        elif features.isFeature(sensorFeatureFactory.SIMULATED_ORIENTATION_SENSORS):
            raise Exception("No Simulation Sensors")
        elif features.isFeature(sensorFeatureFactory.NO_ORIENTATION):
            AccelerometerSensorFactory.allBinaryAccelerometerSensor = NoAccelerometerSensor()
        else:
            raise Exception("Not Such SensorFeature")
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.input.gyro.AllBinaryOrientationSensor import AllBinaryOrientationSensor
        return AccelerometerSensorFactory.allBinaryAccelerometerSensor
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.SensorFeatureFactory import SensorFeatureFactory
# from org.allbinary.input.gyro.AllBinaryOrientationSensor import AllBinaryOrientationSensor


def _AccelerometerSensorFactory_allBinaryAccelerometerSensor():
    from ab.org.allbinary.input.gyro.AllBinaryOrientationSensor import AllBinaryOrientationSensor
    return AllBinaryOrientationSensor.NULL_ALLBINARY_ORIENTATION_SENSOR

lazy_static(AccelerometerSensorFactory, "allBinaryAccelerometerSensor", _AccelerometerSensorFactory_allBinaryAccelerometerSensor)

