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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class TrackingEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("layerInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.layerInterface = AllBinaryLayer.NULL_ALLBINARY_LAYER
    

    @java_hints(allBinaryLayerInterface="object")
    def __init__(self, allBinaryLayerInterface):
        TrackingEvent._java_defaults(self)
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(TrackingEvent, self).__init__(allBinaryLayerInterface)
        TrackingEvent._init_fields(self)
        if allBinaryLayerInterface is not TrackingEventHandler.getInstance():
            self.setLayerInterface(allBinaryLayerInterface)
    

    @java_hints(anyType="object")
    def init(self, anyType):
        self.setSource(anyType)
    

    def getLayerInterface(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.layerInterface
    

    @java_hints(layerInterface="AllBinaryLayer")
    def setLayerInterface(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.layerInterface = layerInterface
    

    @java_hints(layerInterface="AllBinaryLayer")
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


