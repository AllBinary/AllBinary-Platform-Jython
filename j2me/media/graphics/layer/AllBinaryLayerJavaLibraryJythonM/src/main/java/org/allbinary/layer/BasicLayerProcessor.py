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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicLayerProcessor(object):
    NULL_LAYER_PROCESSOR = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.list_ = BasicArrayListD()
    

    def __init__(self):
        BasicLayerProcessor._init_fields(self)
    

    def add(self, layerInterface):
        if not (self.list_.contains(layerInterface)):
            self.list_.add(layerInterface)
    

    # throws Exception
    def process(self, allBinaryLayerManager):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        raise Exception(CommonStrings.getInstance().NOT_IMPLEMENTED)
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _BasicLayerProcessor_NULL_LAYER_PROCESSOR():
    return BasicLayerProcessor()

lazy_static(BasicLayerProcessor, "NULL_LAYER_PROCESSOR", _BasicLayerProcessor_NULL_LAYER_PROCESSOR)

