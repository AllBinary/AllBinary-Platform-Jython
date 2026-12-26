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
# package org.allbinary.bounds

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.bounds.event.BoundsChangeEventListener import BoundsChangeEventListener


class LayerBounds(BoundsChangeEventListener):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "rectangle" not in vars(self): self.rectangle = None
    

    @java_hints(rectangle="Rectangle")
    def __init__(self, rectangle):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        LayerBounds._init_fields(self)
        self.rectangle = rectangle
    

    def getRectangleP(self):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        return self.rectangle
    

    @java_hints(boundsVisitorInterface="BoundsVisitorInterface")
    def visit(self, boundsVisitorInterface):
        pass
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(boundsChangeEvent="BoundsChangeEvent")
    def onBoundsChangeEvent(self, boundsChangeEvent):
        from ab.org.allbinary.bounds.event.BoundsChangeEvent import BoundsChangeEvent
        self.rectangle = boundsChangeEvent.getRectangle()
# from org.allbinary.bounds.event.BoundsChangeEvent import BoundsChangeEvent
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings


