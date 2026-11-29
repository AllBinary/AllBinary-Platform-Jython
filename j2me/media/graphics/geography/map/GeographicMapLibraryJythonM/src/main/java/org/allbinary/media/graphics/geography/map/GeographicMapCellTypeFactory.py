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
# package org.allbinary.media.graphics.geography.map

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GeographicMapCellTypeFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.geographicMapCellTypeArray = [None] * (512)

    def __init__(self):
        GeographicMapCellTypeFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GeographicMapCellTypeFactory.instance
    

    def get(self, type_):
        return self.geographicMapCellTypeArray[type_]
    

    def getGeographicMapCellTypeArray(self):
        return self.geographicMapCellTypeArray
    

    def getStartType(self):
        raise RuntimeError()
    

    def getEndType(self):
        raise RuntimeError()
    

    def getEmptyType(self):
        raise RuntimeError()
    

    def isPath(self, cellType):
        raise RuntimeError()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _GeographicMapCellTypeFactory_instance():
    return GeographicMapCellTypeFactory()

lazy_static(GeographicMapCellTypeFactory, "instance", _GeographicMapCellTypeFactory_instance)

