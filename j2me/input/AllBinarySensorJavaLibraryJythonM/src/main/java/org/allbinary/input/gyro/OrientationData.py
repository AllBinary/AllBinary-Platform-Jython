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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OrientationData(object):
    SINGLETON = None

    def _init_fields(self):
        self.ORIENTATION_SENSOR_INPUT = "Orientation Sensor Input"
        self.ORIENTATION_TYPE = "Orientation Type"
    

    def __init__(self):
        OrientationData._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OrientationData.SINGLETON


def _OrientationData_SINGLETON():
    return OrientationData()

lazy_static(OrientationData, "SINGLETON", _OrientationData_SINGLETON)

