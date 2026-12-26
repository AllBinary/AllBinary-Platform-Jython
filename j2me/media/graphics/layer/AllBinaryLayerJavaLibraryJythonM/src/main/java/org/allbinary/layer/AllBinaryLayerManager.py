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
# package org.allbinary.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.org.allbinary.layer.LayerManager import LayerManager


@java_inherited_overloads
class AllBinaryLayerManager(LayerManager):
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("lockObject", None)
        vars(self).setdefault("layerManagerEventHandler", None)
        vars(self).setdefault("createLayerManagerEvent", None)
        vars(self).setdefault("deleteLayerManagerEvent", None)
        vars(self).setdefault("basicLayerProcessorArray", None)

    def _init_fields(self):
        from ab.org.allbinary.layer.event.LayerManagerEvent import LayerManagerEvent
        from ab.org.allbinary.layer.event.LayerManagerEventHandler import LayerManagerEventHandler
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.layerManagerEventHandler = LayerManagerEventHandler.getInstance()
        self.createLayerManagerEvent = LayerManagerEvent(self, self.layerManagerEventHandler.CREATE)
        self.deleteLayerManagerEvent = LayerManagerEvent(self, self.layerManagerEventHandler.DELETE)
        self.basicLayerProcessorArray = [None] * (0)
    

    def __init__(self):
        AllBinaryLayerManager._java_defaults(self)
        from ab.org.allbinary.layer.LayerManagerNoDebug import LayerManagerNoDebug
        super(AllBinaryLayerManager, self).__init__(LayerManagerNoDebug.getInstance())
        AllBinaryLayerManager._init_fields(self)
    

    def getLayerProcessorArray(self):
        return self.basicLayerProcessorArray
    

    @java_hints(layerProcessorArray="list[LayerProcessor]")
    def setLayerProcessorArray(self, layerProcessorArray):
        self.basicLayerProcessorArray = layerProcessorArray
    

    def log(self):
        size = len(self.basicLayerProcessorArray)
        for index in range(0, size):
            layerProcessorInterface = self.basicLayerProcessorArray[index]
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
    def append(self, layerInterface):
        if not (self.contains(layerInterface)):
            self.appendProcessors(layerInterface)
            java_super_call(super(AllBinaryLayerManager, self), "append", layerInterface)
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer", index="int")
    def appendAt(self, layerInterface, index):
        if not (self.contains(layerInterface)):
            self.appendProcessors(layerInterface)
            java_super_call(super(AllBinaryLayerManager, self), "appendAt", layerInterface, index)
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
    def appendProcessors(self, layerInterface):
        self.createLayerManagerEvent.setLayerInterface(layerInterface)
        self.layerManagerEventHandler.fireEvent(self.createLayerManagerEvent)
        layerProcessorInterface = None
        index = len(self.basicLayerProcessorArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            layerProcessorInterface = self.basicLayerProcessorArray[index]
            if layerProcessorInterface.isProcessorLayer(layerInterface):
                layerProcessorInterface.getLayerManager().append(layerInterface)
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
    def remove(self, layerInterface):
        with java_monitor(self.lockObject):
            self.deleteLayerManagerEvent.setLayerInterface(layerInterface)
            self.layerManagerEventHandler.fireDeleteEvent(self.deleteLayerManagerEvent)
            layerProcessorInterface = None
            index = len(self.basicLayerProcessorArray)
            while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
                layerProcessorInterface = self.basicLayerProcessorArray[index]
                layerProcessorInterface.getLayerManager().remove(layerInterface)
            java_super_call(super(AllBinaryLayerManager, self), "remove", layerInterface)
    

    # throws Exception
    def process(self):
        layerProcessorInterface = None
        size = len(self.basicLayerProcessorArray)
        for index in range(0, size):
            layerProcessorInterface = self.basicLayerProcessorArray[index]
            layerProcessorInterface.process(self)
    

    # throws Exception
    def cleanup(self):
        layerProcessorInterface = None
        size = len(self.basicLayerProcessorArray)
        for index in range(0, size):
            layerProcessorInterface = self.basicLayerProcessorArray[index]
            layerProcessorInterface.getLayerManager().cleanup()
        java_super_call(super(AllBinaryLayerManager, self), "cleanup")
# from org.allbinary.layer.event.LayerManagerEvent import LayerManagerEvent
# from org.allbinary.layer.event.LayerManagerEventHandler import LayerManagerEventHandler
# from org.allbinary.thread.SynchObject import SynchObject


