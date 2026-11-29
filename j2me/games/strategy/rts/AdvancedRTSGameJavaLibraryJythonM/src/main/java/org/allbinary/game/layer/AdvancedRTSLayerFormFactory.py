# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.input.RTSLayerFormFactory import RTSLayerFormFactory


@java_inherited_overloads
class AdvancedRTSLayerFormFactory(RTSLayerFormFactory):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("scrollSelectionForm", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "scrollSelectionForm" not in vars(self): self.scrollSelectionForm = None
    

    def __init__(self, label, itemArrayFactoryInterface):
        AdvancedRTSLayerFormFactory._java_defaults(self)
        from ab.org.allbinary.game.layer.RTSScrollSelectionFormFactory import RTSScrollSelectionFormFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.graphics.form.item.ItemArraySingletonFactoryInterface import ItemArraySingletonFactoryInterface
        super(AdvancedRTSLayerFormFactory, self).__init__()
        AdvancedRTSLayerFormFactory._init_fields(self)
        scrollSelectionForm = ScrollSelectionForm.getNullScrollSelectionForm()
        try:
            items = itemArrayFactoryInterface.getItems()
            scrollSelectionForm = RTSScrollSelectionFormFactory.getInstance(label, items)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR, e)
        self.scrollSelectionForm = scrollSelectionForm
    

    def getInstance(self, rtsLayer):
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        return self.scrollSelectionForm
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.graphics.form.item.ItemArraySingletonFactoryInterface import ItemArraySingletonFactoryInterface


