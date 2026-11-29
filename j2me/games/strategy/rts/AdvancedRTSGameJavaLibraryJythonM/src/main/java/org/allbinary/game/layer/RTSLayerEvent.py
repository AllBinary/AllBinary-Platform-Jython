# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot  
# Generated Code Do Not Modify
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class RTSLayerEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("rtsLayer", None)

    def _init_fields(self):
        self.rtsLayer = NullPathFindingLayer.NULL_PATH_FINDING_LAYER
    

    def __init__(self, rtsLayer):
        RTSLayerEvent._java_defaults(self)
        super(RTSLayerEvent, self).__init__(rtsLayer)
        RTSLayerEvent._init_fields(self)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("RTSLayerEvent: \n")
        stringBuffer.append("RTSLayer: ")
        stringBuffer.append(unicode(self.getRtsLayer()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def getRtsLayer(self):
        return self.rtsLayer
    

    def setRtsLayer(self, rtsLayer):
        self.rtsLayer = rtsLayer
# from org.allbinary.logic.string.StringMaker import StringMaker
from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer


