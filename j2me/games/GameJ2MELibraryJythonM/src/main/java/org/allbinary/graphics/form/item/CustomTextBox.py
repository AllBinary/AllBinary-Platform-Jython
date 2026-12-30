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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.displayable.canvas.GameCommandCanvas import GameCommandCanvas
from ab.org.allbinary.game.input.event.RawKeyEventListener import RawKeyEventListener


@java_inherited_overloads
class CustomTextBox(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(GameCommandCanvas, RawKeyEventListener))
    def _java_defaults(self):
        vars(self).setdefault("textFieldItem", None)
        vars(self).setdefault("inputFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        if "textFieldItem" not in vars(self): self.textFieldItem = None
        self.inputFactory = InputFactory.getInstance()
    

    @java_hints(cmdListener="CommandListener", label="str", text="str", maxSize="int", constraints="int", font="Font", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, cmdListener, label, text, maxSize, constraints, font, backgroundBasicColor, foregroundBasicColor):
        CustomTextBox._java_defaults(self)
        from ab.org.allbinary.graphics.form.item.ABTextFieldItem import ABTextFieldItem
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.validation.TextItemVisitor import TextItemVisitor
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(CustomTextBox, self).__init__(cmdListener, label, backgroundBasicColor, foregroundBasicColor)
        CustomTextBox._init_fields(self)
        stringUtil = StringUtil.getInstance()
        textFieldItem = ABTextFieldItem(self, TextItemVisitor(), stringUtil.EMPTY_STRING, stringUtil.EMPTY_STRING, maxSize, 0, stringUtil.EMPTY_STRING, font, backgroundBasicColor, foregroundBasicColor)
        textFieldItem.setString(text)
        self.textFieldItem = textFieldItem
        self.setTitle(label)
    

    def submit(self):
        pass
    

    @java_hints(keyCode="int", deviceId="int", repeated="bool")
    def onEventRaw(self, keyCode, deviceId, repeated):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.START).appendint(keyCode)), self, "onEvent")
        self.keyPressedByDevice(keyCode, deviceId)
    

    @java_hints(keyCode="int")
    def keyPressed(self, keyCode):
        self.keyPressedByDevice(keyCode, 0)
    

    @java_hints(keyCode="int")
    def keyReleased(self, keyCode):
        self.keyReleasedByDevice(keyCode, 0)
    

    @java_hints(keyCode="int")
    def keyRepeated(self, keyCode):
        self.keyRepeatedByDevice(keyCode, 0)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyPressedByDevice(self, keyCode, deviceId):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.game.input.PlatformKeyFactory import PlatformKeyFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        try:
            self.logUtil.putF(unicode(StringMaker().append(CommonSeps.getInstance().SPACE).appendint(keyCode)), self, self.gameInputStrings.KEY_PRESSED)
            platformKeyFactory = PlatformKeyFactory.getInstance()
            input = self.inputFactory.getInstanceById(keyCode)
            if platformKeyFactory.isSubmission(input):
                self.submit()
            else:
                self.textFieldItem.keyPressed(keyCode)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.gameInputStrings.KEY_PRESSED, e)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyReleasedByDevice(self, keyCode, deviceId):
        pass
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        graphics.setColor(self.backgroundColor)
        graphics.fillRect(0, 0, self.displayInfo.getLastWidth(), self.displayInfo.getLastHeight())
        graphics.setColor(self.foregroundColor)
        if not (java_predicate(J2MEUtil, "isJ2ME")):
            graphics.drawString(self.getTitle(), 8, 1, 0)
        self.paintXY(graphics, 8, graphics.getFont().getHeight() + 2)
        java_super_call(super(CustomTextBox, self), "paint", graphics)
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.textFieldItem.paintXY(graphics, x, y)
    

    def getTextFieldItem(self):
        return self.textFieldItem
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.game.input.Input import Input
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.game.input.PlatformKeyFactory import PlatformKeyFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.form.item.validation.TextItemVisitor import TextItemVisitor
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps


