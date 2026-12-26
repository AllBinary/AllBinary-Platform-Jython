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
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class CommandTextItemArrayFactory(object):

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
        if "visitorInterface" not in vars(self): self.visitorInterface = None
    

    @java_hints(visitorInterface="Visitor")
    def __init__(self, visitorInterface):
        from ab.org.allbinary.logic.util.visitor.Visitor import Visitor
        CommandTextItemArrayFactory._init_fields(self)
        self.visitorInterface = visitorInterface
    

    @java_hints(vector="object", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def getInstance(self, vector, backgroundBasicColor, foregroundBasicColor):
        from ab.org.allbinary.graphics.form.item.CommandTextItem import CommandTextItem
        from ab.javax.microedition.lcdui.Command import Command
        from ab.javax.microedition.lcdui.ImageItem import ImageItem
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.form.ScreenInfo import ScreenInfo
        from ab.org.allbinary.logic.VectorUtil import VectorUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        vectorUtil = VectorUtil.getInstance()
        size = vectorUtil.getSize(vector)
        self.list_.clear()
        textItem = None
        priorityLimit = 7
        displayInfo = DisplayInfoSingleton.getInstance()
        isLargeEnoughDisplayForBigMenu = (java_predicate(displayInfo, "isPortrait") and displayInfo.getLastHeight() >= ScreenInfo.getInstance().MEDIUM_WIDTH) or (not (java_predicate(displayInfo, "isPortrait")) and displayInfo.getLastWidth() >= ScreenInfo.getInstance().MEDIUM_WIDTH)
        if not (isLargeEnoughDisplayForBigMenu) and size > 3:
            priorityLimit = 3
        command = None
        for index in range(0, size):
            command = vectorUtil.elementAt(vector, index)
            if command.getPriority() < priorityLimit:
                aBoolean = self.visitorInterface.visit(command)
                if aBoolean:
                    textItem = CommandTextItem(command, ImageItem.LAYOUT_DEFAULT, StringUtil.getInstance().EMPTY_STRING, backgroundBasicColor, foregroundBasicColor)
                    self.list_.add(textItem)
        textItemArray = [None] * (self.list_.size())
        size2 = len(textItemArray)
        for index in range(0, size2):
            textItemArray[index] = self.list_.objectArray[index]
        return textItemArray
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.ImageItem import ImageItem
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.form.ScreenInfo import ScreenInfo
# from org.allbinary.logic.VectorUtil import VectorUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.visitor.Visitor import Visitor
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


