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
# package org.allbinary.game.tracking

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class TrackingEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("layerInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.layerInterface = AllBinaryLayer.NULL_ALLBINARY_LAYER
    

    def __init__(self, allBinaryLayerInterface):
        TrackingEvent._java_defaults(self)
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(TrackingEvent, self).__init__(allBinaryLayerInterface)
        TrackingEvent._init_fields(self)
        if allBinaryLayerInterface != TrackingEventHandler.getInstance():
            self.setLayerInterface(allBinaryLayerInterface)
    

    def init(self, anyType):
        self.setSource(anyType)
    

    def getLayerInterface(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.layerInterface
    

    def setLayerInterface(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.layerInterface = layerInterface
    

    def setLayerInterfaceForCircularStaticPool(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.layerInterface = layerInterface
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("TrackingEvent: \n")
        stringBuffer.append("LayerInterface: ")
        stringBuffer.append(unicode(self.layerInterface))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.string.StringMaker import StringMaker


