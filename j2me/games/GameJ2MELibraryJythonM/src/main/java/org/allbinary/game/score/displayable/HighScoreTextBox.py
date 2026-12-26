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
# package org.allbinary.game.score.displayable

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.form.item.CustomTextBox import CustomTextBox


@java_inherited_overloads
class HighScoreTextBox(CustomTextBox):
    def _java_defaults(self):
        vars(self).setdefault("virtualKeyboardEventHandler", None)
        vars(self).setdefault("highScoreUtil", None)
        vars(self).setdefault("pleaseWait", None)
        vars(self).setdefault("paintable", None)
        vars(self).setdefault("submitted", False)

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.graphics.paint.SimpleTextPaintable import SimpleTextPaintable
        from ab.org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
        self.virtualKeyboardEventHandler = VirtualKeyboardEventHandler.getInstance()
        if "highScoreUtil" not in vars(self): self.highScoreUtil = None
        self.pleaseWait = SimpleTextPaintable(self.commonStrings.PLEASE_WAIT, BasicColorFactory.getInstance().WHITE)
        self.paintable = NullPaintable.getInstance()
        self.submitted = False
    

    @java_hints(highScoresFactoryInterface="HighScoresFactoryInterface", highScoresHelper="HighScoresHelperBaseInterface", abeClientInformation="AbeClientInformationInterface", gameInfo="GameInfo", cmdListener="CommandListener", name="str", highScore="HighScore", backgrounBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, highScoresFactoryInterface, highScoresHelper, abeClientInformation, gameInfo, cmdListener, name, highScore, backgrounBasicColor, foregroundBasicColor):
        HighScoreTextBox._java_defaults(self)
        from ab.org.allbinary.game.score.displayable.HighScoreUtil import HighScoreUtil
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.TextField import TextField
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.score.HighScore import HighScore
        from ab.org.allbinary.game.score.HighScoresHelperBaseInterface import HighScoresHelperBaseInterface
        from ab.org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.InApplicationPurchaseFactory import InApplicationPurchaseFactory
        super(HighScoreTextBox, self).__init__(cmdListener, "New High Score Enter Name:", name, 12, TextField.ANY, Font.getDefaultFont(), backgrounBasicColor, foregroundBasicColor)
        HighScoreTextBox._init_fields(self)
        self.highScoreUtil = HighScoreUtil(highScoresFactoryInterface, highScoresHelper, abeClientInformation, gameInfo, cmdListener, name, highScore)
        operatingSystemInterface = OperatingSystemFactory.getInstance().getOperatingSystemInstance()
        if java_predicate(operatingSystemInterface, "isOverScan"):
            username = InApplicationPurchaseFactory.getInstance().getUserName()
            self.getTextFieldItem().setString(username)
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.org.allbinary.game.score.displayable.HighScoreUtil import HighScoreUtil
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.PostGameCommandFactory import PostGameCommandFactory
        self.removeAllCommands()
        PostGameCommandFactory.getInstance().addCommands(self)
        self.addCommand(HighScoreUtil.SUBMIT_TEXTBOX_COMMAND)
        self.setCommandListener(cmdListener)
    

    def open(self):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        self.virtualKeyboardEventHandler.open()
        self.paintable = NullPaintable.getInstance()
        java_super_call(super(HighScoreTextBox, self), "open")
    

    # throws Exception
    def close(self):
        from ab.org.allbinary.game.score.displayable.HighScoreUtil import HighScoreUtil
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        self.virtualKeyboardEventHandler.close()
        self.paintable = self.pleaseWait
        self.repaintBehavior.onChangeRepaint(self)
        java_super_call(super(HighScoreTextBox, self), "close")
        self.removeCommand(HighScoreUtil.SUBMIT_TEXTBOX_COMMAND)
        self.update()
        if self.submitted:
            self.highScoreUtil.saveHighScore()
        else:
            pass
        self.paintable = NullPaintable.getInstance()
        self.repaintBehavior.onChangeRepaint(self)
    

    # throws Exception
    def update(self):
        name = self.getTextFieldItem().getString()
        self.highScoreUtil.update(name)
        java_super_call(super(HighScoreTextBox, self), "update")
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(HighScoreTextBox, self), "paint", graphics)
        self.paintable.paint(graphics)
    

    def saveHighScore(self):
        self.highScoreUtil.saveHighScore()
    

    def submit(self):
        self.highScoreUtil.submit(self)
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.TextField import TextField
# from org.allbinary.PostGameCommandFactory import PostGameCommandFactory
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.score.HighScore import HighScore
# from org.allbinary.game.score.HighScoresHelperBaseInterface import HighScoresHelperBaseInterface
# from org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.graphics.paint.SimpleTextPaintable import SimpleTextPaintable
# from org.allbinary.input.event.VirtualKeyboardEventHandler import VirtualKeyboardEventHandler
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.InApplicationPurchaseFactory import InApplicationPurchaseFactory


