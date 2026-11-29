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

# from java.awt.Point import Point


class PointFactory(object):
    pointArray = [[None] * (3000) for _ in range(3000)]
    

    def __init__(self):
        pass
    

    @staticmethod
    def getInstance(x, y):
        point = PointFactory.pointArray[x][y]
        if point is None:
            PointFactory.pointArray[x][y] = Point(x, y)
            point = PointFactory.pointArray[x][y]
        return point


