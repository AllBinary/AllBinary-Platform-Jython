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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.input.gyro.AllBinaryOrientationSensor import AllBinaryOrientationSensor


@java_inherited_overloads
class NoAccelerometerSensor(AllBinaryOrientationSensor):
    

    def __init__(self):
        super(NoAccelerometerSensor, self).__init__()
    

    # throws Exception
    def getOrientation(self):
        from ab.org.allbinary.logic.math.Orientation import Orientation
        return Orientation.NONE
    

    def onSensorChange(self):
        pass
# from org.allbinary.logic.math.Orientation import Orientation


