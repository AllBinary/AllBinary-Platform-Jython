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
# package org.allbinary.math

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class LayerDistanceUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        self.mathUtil = MathUtil.getInstance()

    def __init__(self):
        LayerDistanceUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return LayerDistanceUtil.instance
    

    def getDistance(self, layerInterface, layerInterface2):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        dx = (layerInterface.getXP() + layerInterface.getHalfWidth()) - (layerInterface2.getXP() + layerInterface2.getHalfWidth())
        dy = (layerInterface.getYP() + layerInterface.getHalfHeight()) - (layerInterface2.getYP() + layerInterface2.getHalfHeight())
        return int(self.mathUtil.sqrt((dx * dx) + (dy * dy)))
    

    def getDistance3D(self, layerInterface, layerInterface2):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        dx = (layerInterface.getXP() + layerInterface.getHalfWidth()) - (layerInterface2.getXP() + layerInterface2.getHalfWidth())
        dy = (layerInterface.getYP() + layerInterface.getHalfHeight()) - (layerInterface2.getYP() + layerInterface2.getHalfHeight())
        dz = (layerInterface.getZP() + layerInterface.getHalfDepth()) - (layerInterface2.getZP() + layerInterface2.getHalfDepth())
        return int(self.mathUtil.sqrt((dx * dx) + (dy * dy) + (dz * dz)))
    

    def getDistanceAt(self, layerInterface, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        dx = layerInterface.getXP() - point.getX()
        dy = layerInterface.getYP() - point.getY()
        return int(self.mathUtil.sqrt((dx * dx) + (dy * dy)))
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.math.MathUtil import MathUtil


def _LayerDistanceUtil_instance():
    return LayerDistanceUtil()

lazy_static(LayerDistanceUtil, "instance", _LayerDistanceUtil_instance)

