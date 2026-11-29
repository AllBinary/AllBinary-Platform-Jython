# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.graphics.displayable.screen

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class DisplayPointScalar(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return DisplayPointScalar.instance
    

    def __init__(self):
        pass
    

    def processX(self, value):
        return value
    

    def processY(self, value):
        return value
    

    def process(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return point
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton


def _DisplayPointScalar_instance():
    return DisplayPointScalar()

lazy_static(DisplayPointScalar, "instance", _DisplayPointScalar_instance)

