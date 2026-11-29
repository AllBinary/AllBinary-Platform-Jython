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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class PointFactory(object):
    instance = None

    def _init_fields(self):
        self.ZERO_ZERO = self.createXYZ(0, 0, 0)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return PointFactory.instance
    

    def init(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        pass
    

    def __init__(self):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        PointFactory._init_fields(self)
    

    def createXY(self, x, y):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return GPoint(x, y, 0)
    

    def createXYZ(self, x, y, z):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return GPoint(x, y, z)
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from jsinterop.annotations.JsProperty import JsProperty


def _PointFactory_instance():
    return PointFactory()

lazy_static(PointFactory, "instance", _PointFactory_instance)

