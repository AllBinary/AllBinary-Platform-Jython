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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.form.ScrollCurrentSelectionForm import ScrollCurrentSelectionForm


@java_inherited_overloads
class CommandCurrentSelectionForm(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ScrollCurrentSelectionForm, UpdateMyFontInterface))
    BUTTON_GAP = 3
    def _java_defaults(self):
        vars(self).setdefault("commandFormColors", None)
        vars(self).setdefault("selectedAnimationArray", None)
        vars(self).setdefault("unSelectedAnimationArray", None)

    def _init_fields(self):
        from ab.org.allbinary.animation.Animation import Animation
        self.commandFormColors = CommandFormColors.getInstance()
        self.selectedAnimationArray = [None] * (16)
        self.unSelectedAnimationArray = [None] * (16)
    

    @java_hints(width="int")
    def centeredLeft(self, width):
        return java_divide((self.rectangle.getMaxX() - width), 2)
    

    @java_hints(index="int", item="ABCustomItem", dx="int", dy="int")
    def getXVerticalForm(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        buttonWidth = item.getMinimumWidth() + self.border - CommandCurrentSelectionForm.BUTTON_GAP
        return (_jw if [_jw for _jw in (self.centeredLeft(buttonWidth) - dx + self.halfBorder + CommandCurrentSelectionForm.BUTTON_GAP,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(index="int", item="ABCustomItem", dx="int", dy="int")
    def getSelectedIndexForPointVerticalDx(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return self.centeredLeft(item.getMinimumWidth() + self.border)
    

    @java_hints(title="str", items="list[ABCustomItem]", border="int", moveForSmallScreen="bool", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, title, items, border, moveForSmallScreen, backgroundBasicColor, foregroundBasicColor):
        CommandCurrentSelectionForm._java_defaults(self)
        from ab.org.allbinary.graphics.form.ItemPaintableFactory import ItemPaintableFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        super(CommandCurrentSelectionForm, self).__init__(title, items, ItemPaintableFactory.getInstance(), border, -3, moveForSmallScreen, backgroundBasicColor, foregroundBasicColor)
        CommandCurrentSelectionForm._init_fields(self)
        self.initAnimations()
        self.addAll(items)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.updateAll(graphics, self.getAllitems())
        java_super_call(super(CommandCurrentSelectionForm, self), "updateMeasurement", graphics)
    

    def initAnimations(self):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        nullAnimation = NullAnimationFactory.getFactoryInstance().getInstance(0)
        index = len(self.selectedAnimationArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.selectedAnimationArray[index] = nullAnimation
        index = len(self.unSelectedAnimationArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.unSelectedAnimationArray[index] = nullAnimation
    

    @java_hints(items="list[ABCustomItem]")
    def addAll(self, items):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        index = len(items)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.addAt(index, items[index])
    

    @java_hints(index="int", item="ABCustomItem")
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
        adjustedBorder = CommandCurrentSelectionForm.BUTTON_GAP
        offset = (_jw if [_jw for _jw in (-(_jw if [_jw for _jw in (self.halfBorder + adjustedBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        rectWidth = (_jw if [_jw for _jw in (width + self.border - adjustedBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        rectHeight = (_jw if [_jw for _jw in (height + self.border - adjustedBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if java_predicate(J2MEUtil, "isJ2ME") or java_predicate(J2MEUtil, "isHTML"):
            self.selectedAnimationArray.__setitem__(index, RectangleAdjustedAnimation(rectWidth, rectHeight, offset, offset, selectedButtonColor))
        else:
            self.selectedAnimationArray.__setitem__(index, RectangleFilledAdjustedAnimation(rectWidth, rectHeight, offset, offset, selectedButtonColor))
        adjustedBorder = 4
        if java_predicate(J2MEUtil, "isJ2ME") or java_predicate(J2MEUtil, "isHTML"):
            self.unSelectedAnimationArray.__setitem__(index, RectangleAdjustedAnimation(rectWidth, rectHeight, offset, offset, buttonColor))
        else:
            self.unSelectedAnimationArray.__setitem__(index, RectangleFilledAdjustedAnimation(rectWidth, rectHeight, offset, offset, buttonColor))
    

    @java_hints(graphics="Graphics", items="list[ABCustomItem]")
    def updateAll(self, graphics, items):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        index = len(items)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            items[index].preMeasurement(graphics)
            self.updateAt(index, items[index])
    

    @java_hints(index="int", item="ABCustomItem")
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
        adjustedBorder = CommandCurrentSelectionForm.BUTTON_GAP
        offset = (_jw if [_jw for _jw in (-(_jw if [_jw for _jw in (self.halfBorder + adjustedBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        rectWidth = (_jw if [_jw for _jw in (width + self.border - adjustedBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        rectHeight = (_jw if [_jw for _jw in (height + self.border - adjustedBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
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
    

    @java_hints(item="ABCustomItem")
    def append(self, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        result = java_super_call(super(CommandCurrentSelectionForm, self), "append", item)
        self.addAt(result, item)
        return result
    

    @java_hints(itemNum="int")
    def delete(self, itemNum):
        java_super_call(super(CommandCurrentSelectionForm, self), "delete", itemNum)
    

    def deleteAll(self):
        self.initAnimations()
        java_super_call(super(CommandCurrentSelectionForm, self), "deleteAll")
    

    @java_hints(itemNum="int", item="ABCustomItem")
    def insert(self, itemNum, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        java_super_call(super(CommandCurrentSelectionForm, self), "insert", itemNum, item)
    

    @java_hints(itemNum="int", item="ABCustomItem")
    def set(self, itemNum, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        java_super_call(super(CommandCurrentSelectionForm, self), "set", itemNum, item)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        java_super_call(super(CommandCurrentSelectionForm, self), "paint", graphics)
    

    # throws Exception
    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", x="int", y="int", buttonBasicColor="BasicColor")
    def paintButton(self, graphics, index, item, x, y, buttonBasicColor):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        offset = (_jw if [_jw for _jw in (self.halfBorder + CommandCurrentSelectionForm.BUTTON_GAP,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        width = item.getMinimumWidth() + self.border - CommandCurrentSelectionForm.BUTTON_GAP
        height = item.getMinimumHeight() + self.border - CommandCurrentSelectionForm.BUTTON_GAP
        graphics.setColor(int(buttonBasicColor))
        graphics.fillRect((_jw if [_jw for _jw in (x - offset,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y - offset,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), width, height)
        graphics.setColor(int(self.commandFormColors.getTextBasicColor()))
        graphics.drawRect((_jw if [_jw for _jw in (x - offset,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y - offset,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), width, height)
        item.paintUnselected(graphics, (_jw if [_jw for _jw in (x - offset,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) + ((width - graphics.getFont().stringWidth(item.getLabel())) >> 1), (_jw if [_jw for _jw in (y - offset,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) + ((height - item.getMinimumHeight()) >> 1))
        return self.scrollSelectionFormFormTypeItemIndexPaintable.paint(graphics, index, item, x, y)
    

    # throws Exception
    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", x="int", y="int")
    def paintItem(self, graphics, index, item, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        if java_predicate(self.commandFormColors, "isSet"):
            return self.paintButton(graphics, index, item, x, y, self.commandFormColors.getSelectedButtonBasicColor())
        self.selectedAnimationArray[index].paintXY(graphics, x, y)
        return java_super_call(super(CommandCurrentSelectionForm, self), "paintItem", graphics, index, item, x, y)
    

    # throws Exception
    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", x="int", y="int")
    def paintUnselectedItem(self, graphics, index, item, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        if java_predicate(self.commandFormColors, "isSet"):
            return self.paintButton(graphics, index, item, x, y, self.commandFormColors.getButtonBasicColor())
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
from ab.org.allbinary.graphics.form.CommandFormColors import CommandFormColors


