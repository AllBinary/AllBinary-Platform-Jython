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

from ab.org.allbinary.layer.LayerProcessorInterface import LayerProcessorInterface


class LayerProcessor(LayerProcessorInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        if "layerManager" not in vars(self): self.layerManager = None
    

    def __init__(self, layerManager):
        LayerProcessor._init_fields(self)
        self.layerManager = layerManager
    

    # throws Exception
    def processAt(self, allBinaryLayerManager, layerInterface, index):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def isProcessorLayer(self, layerInterface):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    def getLayerManager(self):
        return self.layerManager
    

    # throws Exception
    def process(self, allBinaryLayerManager):
        layerManager = self.getLayerManager()
        size = layerManager.getSize()
        for index in range(0, size):
            self.processAt(allBinaryLayerManager, layerManager.getLayerAt(index), index)
# from org.allbinary.string.CommonStrings import CommonStrings


