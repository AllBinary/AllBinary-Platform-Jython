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
# package org.allbinary.game.displayable.screen

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.form.item.CustomTextBox import CustomTextBox


@java_inherited_overloads
class LicenseRegistrationTextBox(CustomTextBox):
    DISPLAY_COMMAND = None
    SUBMIT_COMMAND = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("pleaseWaitPaintable", None)
        vars(self).setdefault("paintable", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.graphics.paint.SimpleTextPaintable import SimpleTextPaintable
        self.logUtil = LogUtil.getInstance()
        self.pleaseWaitPaintable = SimpleTextPaintable(self.commonStrings.PLEASE_WAIT, BasicColorFactory.getInstance().WHITE)
        self.paintable = NullPaintable.getInstance()
    

    @java_hints(cmdListener="CommandListener", backgrounBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, cmdListener, backgrounBasicColor, foregroundBasicColor):
        LicenseRegistrationTextBox._java_defaults(self)
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.TextField import TextField
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(LicenseRegistrationTextBox, self).__init__(cmdListener, "Enter Registration Code:", StringUtil.getInstance().EMPTY_STRING, 60, TextField.ANY, Font.getDefaultFont(), backgrounBasicColor, foregroundBasicColor)
        LicenseRegistrationTextBox._init_fields(self)
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        self.removeAllCommands()
        self.addCommand(GameCommandsFactory.getInstance().CLOSE_AND_SHOW_GAME_CANVAS)
        self.addCommand(GameCommandsFactory.getInstance().TOGGLE_KEYBOARD)
        self.addCommand(LicenseRegistrationTextBox.SUBMIT_COMMAND)
        self.setCommandListener(cmdListener)
    

    def open(self):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
        try:
            virtualKeyboardEventHandler = VirtualKeyboardEventHandler.getInstance()
            virtualKeyboardEventHandler.fireEvent(virtualKeyboardEventHandler.SHOW_EVENT)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "open", e)
        java_super_call(super(LicenseRegistrationTextBox, self), "open")
        self.paintable = NullPaintable.getInstance()
        self.repaint()
    

    # throws Exception
    def close(self):
        from ab.org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
        try:
            virtualKeyboardEventHandler = VirtualKeyboardEventHandler.getInstance()
            virtualKeyboardEventHandler.fireEvent(virtualKeyboardEventHandler.HIDE_EVENT)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "open", e)
        self.paintable = self.pleaseWaitPaintable
        self.repaint()
        java_super_call(super(LicenseRegistrationTextBox, self), "close")
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(LicenseRegistrationTextBox, self), "paint", graphics)
        self.paintable.paint(graphics)
    

    def submit(self):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        commandListener = self.getCustomCommandListener()
        commandListener.commandAction(LicenseRegistrationTextBox.SUBMIT_COMMAND, self)
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.TextField import TextField
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.graphics.paint.SimpleTextPaintable import SimpleTextPaintable
# from org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler


def _LicenseRegistrationTextBox_DISPLAY_COMMAND():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Register", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 3)

lazy_static(LicenseRegistrationTextBox, "DISPLAY_COMMAND", _LicenseRegistrationTextBox_DISPLAY_COMMAND)

def _LicenseRegistrationTextBox_SUBMIT_COMMAND():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Submit", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 3)

lazy_static(LicenseRegistrationTextBox, "SUBMIT_COMMAND", _LicenseRegistrationTextBox_SUBMIT_COMMAND)

