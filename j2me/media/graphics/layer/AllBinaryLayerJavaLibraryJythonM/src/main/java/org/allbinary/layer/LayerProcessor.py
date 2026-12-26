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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.layer.LayerProcessorInterface import LayerProcessorInterface


class LayerProcessor(LayerProcessorInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        if "layerManager" not in vars(self): self.layerManager = None
    

    @java_hints(layerManager="LayerManager")
    def __init__(self, layerManager):
        LayerProcessor._init_fields(self)
        self.layerManager = layerManager
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager", layerInterface="AllBinaryLayer", index="int")
    def processAt(self, allBinaryLayerManager, layerInterface, index):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
    def isProcessorLayer(self, layerInterface):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    def getLayerManager(self):
        return self.layerManager
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def process(self, allBinaryLayerManager):
        layerManager = self.getLayerManager()
        size = layerManager.getSize()
        for index in range(0, size):
            self.processAt(allBinaryLayerManager, layerManager.getLayerAt(index), index)
# from org.allbinary.string.CommonStrings import CommonStrings


