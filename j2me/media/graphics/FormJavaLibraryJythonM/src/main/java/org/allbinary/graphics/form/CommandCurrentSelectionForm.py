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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.form.ScrollCurrentSelectionForm import ScrollCurrentSelectionForm


@java_inherited_overloads
class CommandCurrentSelectionForm(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ScrollCurrentSelectionForm, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("selectedAnimationArray", None)
        vars(self).setdefault("unSelectedAnimationArray", None)

    def _init_fields(self):
        from ab.org.allbinary.animation.Animation import Animation
        self.selectedAnimationArray = [None] * (16)
        self.unSelectedAnimationArray = [None] * (16)
    

    def __init__(self, title, items, border, moveForSmallScreen, backgroundBasicColor, foregroundBasicColor):
        CommandCurrentSelectionForm._java_defaults(self)
        from ab.org.allbinary.graphics.form.ItemPaintableFactory import ItemPaintableFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        super(CommandCurrentSelectionForm, self).__init__(title, items, ItemPaintableFactory.getInstance(), border, -3, moveForSmallScreen, backgroundBasicColor, foregroundBasicColor)
        CommandCurrentSelectionForm._init_fields(self)
        self.initAnimations()
        self.addAll(items)
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.updateAll(graphics, self.getAllitems())
        java_super_call(super(CommandCurrentSelectionForm, self), "updateMeasurement", graphics)
    

    def initAnimations(self):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        nullAnimation = NullAnimationFactory.getFactoryInstance().getInstance(0)
        index = len(self.selectedAnimationArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.selectedAnimationArray[index] = nullAnimation
        index = len(self.unSelectedAnimationArray)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.unSelectedAnimationArray[index] = nullAnimation
    

    def addAll(self, items):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        index = len(items)
        while True:
            index = index - 1
            if not (index >= 0): break
            self.addAt(index, items[index])
    

    def addAt(self, index, item):
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.animation.vector.RectangleAdjustedAnimation import RectangleAdjustedAnimation
        from ab.org.allbinary.animation.vector.RectangleFilledAdjustedAnimation import RectangleFilledAdjustedAnimation
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        basicColorFactory = BasicColorFactory.getInstance()
        buttonColor = basicColorFactory.TRANSPARENT_GREY
        selectedButtonColor = basicColorFactory.TRANSPARENT_RED
        width = item.getMinimumWidth()
        height = item.getMinimumHeight()
        adjustedBorder = 3
        offset = -self.halfBorder + adjustedBorder
        rectWidth = width + self.border - adjustedBorder
        rectHeight = height + self.border - adjustedBorder
        if java_predicate(J2MEUtil, "isJ2ME") or java_predicate(J2MEUtil, "isHTML"):
            self.selectedAnimationArray[index] = RectangleAdjustedAnimation(rectWidth, rectHeight, offset, offset, selectedButtonColor)
        else:
            self.selectedAnimationArray[index] = RectangleFilledAdjustedAnimation(rectWidth, rectHeight, offset, offset, selectedButtonColor)
        adjustedBorder = 4
        if java_predicate(J2MEUtil, "isJ2ME") or java_predicate(J2MEUtil, "isHTML"):
            self.unSelectedAnimationArray[index] = RectangleAdjustedAnimation(rectWidth, rectHeight, offset, offset, buttonColor)
        else:
            self.unSelectedAnimationArray[index] = RectangleFilledAdjustedAnimation(rectWidth, rectHeight, offset, offset, buttonColor)
    

    def updateAll(self, graphics, items):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        index = len(items)
        while True:
            index = index - 1
            if not (index >= 0): break
            items[index].preMeasurement(graphics)
            self.updateAt(index, items[index])
    

    def updateAt(self, index, item):
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.animation.vector.RectangleAdjustedAnimation import RectangleAdjustedAnimation
        from ab.org.allbinary.animation.vector.RectangleFilledAdjustedAnimation import RectangleFilledAdjustedAnimation
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        basicColorFactory = BasicColorFactory.getInstance()
        buttonColor = basicColorFactory.TRANSPARENT_GREY
        selectedButtonColor = basicColorFactory.TRANSPARENT_RED
        width = item.getMinimumWidth()
        height = item.getMinimumHeight()
        adjustedBorder = 3
        offset = -self.halfBorder + adjustedBorder
        rectWidth = width + self.border - adjustedBorder
        rectHeight = height + self.border - adjustedBorder
        if java_predicate(J2MEUtil, "isJ2ME") or java_predicate(J2MEUtil, "isHTML"):
            rectangleAdjustedAnimation = self.selectedAnimationArray[index]
            rectangleAdjustedAnimation.setWidth(rectWidth)
            rectangleAdjustedAnimation.setHeight(rectHeight)
            rectangleAdjustedAnimation.setOffsetX(offset)
            rectangleAdjustedAnimation.setOffsetY(offset)
            rectangleAdjustedAnimation.setBasicColorP(selectedButtonColor)
        else:
            rectangleAdjustedAnimation = self.selectedAnimationArray[index]
            rectangleAdjustedAnimation.setWidth(rectWidth)
            rectangleAdjustedAnimation.setHeight(rectHeight)
            rectangleAdjustedAnimation.setOffsetX(offset)
            rectangleAdjustedAnimation.setOffsetY(offset)
            rectangleAdjustedAnimation.setBasicColorP(selectedButtonColor)
        adjustedBorder = 4
        if java_predicate(J2MEUtil, "isJ2ME") or java_predicate(J2MEUtil, "isHTML"):
            rectangleAdjustedAnimation = self.unSelectedAnimationArray[index]
            rectangleAdjustedAnimation.setWidth(rectWidth)
            rectangleAdjustedAnimation.setHeight(rectHeight)
            rectangleAdjustedAnimation.setOffsetX(offset)
            rectangleAdjustedAnimation.setOffsetY(offset)
            rectangleAdjustedAnimation.setBasicColorP(buttonColor)
        else:
            rectangleAdjustedAnimation = self.unSelectedAnimationArray[index]
            rectangleAdjustedAnimation.setWidth(rectWidth)
            rectangleAdjustedAnimation.setHeight(rectHeight)
            rectangleAdjustedAnimation.setOffsetX(offset)
            rectangleAdjustedAnimation.setOffsetY(offset)
            rectangleAdjustedAnimation.setBasicColorP(buttonColor)
    

    def getSelectedCommand(self):
        from ab.javax.microedition.lcdui.Command import Command
        from ab.org.allbinary.graphics.form.item.CommandTextItem import CommandTextItem
        index = java_super_call(super(CommandCurrentSelectionForm, self), "getSelectedIndex")
        commandTextItem = self.get(index)
        return commandTextItem.getCommand()
    

    def append(self, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        result = java_super_call(super(CommandCurrentSelectionForm, self), "append", item)
        self.addAt(result, item)
        return result
    

    def delete(self, itemNum):
        java_super_call(super(CommandCurrentSelectionForm, self), "delete", itemNum)
    

    def deleteAll(self):
        self.initAnimations()
        java_super_call(super(CommandCurrentSelectionForm, self), "deleteAll")
    

    def insert(self, itemNum, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        java_super_call(super(CommandCurrentSelectionForm, self), "insert", itemNum, item)
    

    def set(self, itemNum, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        java_super_call(super(CommandCurrentSelectionForm, self), "set", itemNum, item)
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        java_super_call(super(CommandCurrentSelectionForm, self), "paint", graphics)
    

    # throws Exception
    def paintItem(self, graphics, index, item, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        self.selectedAnimationArray[index].paintXY(graphics, x, y)
        return java_super_call(super(CommandCurrentSelectionForm, self), "paintItem", graphics, index, item, x, y)
    

    # throws Exception
    def paintUnselectedItem(self, graphics, index, item, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        self.unSelectedAnimationArray[index].paintXY(graphics, x, y)
        return java_super_call(super(CommandCurrentSelectionForm, self), "paintUnselectedItem", graphics, index, item, x, y)
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.animation.vector.RectangleAdjustedAnimation import RectangleAdjustedAnimation
# from org.allbinary.animation.vector.RectangleFilledAdjustedAnimation import RectangleFilledAdjustedAnimation
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.form.item.CommandTextItem import CommandTextItem
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem


