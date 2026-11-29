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
# package org.allbinary.input.automation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide


class PointHelper(object):
    two = 2.0
    

    def __init__(self):
        pass
    

    @staticmethod
    def getCenterPoint(rectangle):
        from ab.org.allbinary.input.automation.PointFactory import PointFactory
        x = rectangle.getX() + java_divide(rectangle.getWidth(), PointHelper.two)
        y = rectangle.getY() + java_divide(rectangle.getHeight(), PointHelper.two)
        return PointFactory.getInstance(int(x), int(y))
# from java.awt.Point import Point
# from java.awt.Rectangle import Rectangle


