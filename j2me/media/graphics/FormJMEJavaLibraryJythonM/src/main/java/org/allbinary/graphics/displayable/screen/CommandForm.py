# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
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
# package org.allbinary.graphics.displayable.screen

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.javax.microedition.lcdui.Form import Form
from ab.org.allbinary.game.displayable.canvas.MenuListener import MenuListener
from ab.org.allbinary.graphics.displayable.command.MyCommandInterface import MyCommandInterface


@java_inherited_overloads
class CommandForm(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Form, MyCommandInterface, MenuListener))
    NULL_COMMAND_FORM = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("repaintProcessor", None)
        vars(self).setdefault("commandStack", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.repaintProcessor = ScreenRepaintProcessorFactory.getInstance().create(self)
        if "commandStack" not in vars(self): self.commandStack = None
    

    @staticmethod
    def getNullCommandForm():
        from ab.javax.microedition.lcdui.NullCommandListener import NullCommandListener
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if CommandForm.NULL_COMMAND_FORM is NullUtil.getInstance().NULL_OBJECT:
            CommandForm.NULL_COMMAND_FORM = CommandForm(NullCommandListener.NULL_COMMAND_LISTENER, StringUtil.getInstance().EMPTY_STRING, BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)
        return CommandForm.NULL_COMMAND_FORM
    

    @java_hints(commandListener="CommandListener", formTitle="str", backgrounBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, commandListener, formTitle, backgrounBasicColor, foregroundBasicColor):
        CommandForm._java_defaults(self)
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.StdUtil import StdUtil
        super(CommandForm, self).__init__(formTitle)
        CommandForm._init_fields(self)
        self.commandStack = StdUtil.getInstance().createStack()
        try:
            self.repaintProcessor.process()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR, e)
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        pass
    

    def open(self):
        self.logUtil.putF(self.commonStrings.START, self, "open")
    

    # throws Exception
    def close(self):
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CLOSE)
    

    # throws Exception
    def update(self):
        self.repaintProcessor.process()
    

    def getSourceId(self):
        return 0
    

    @java_hints(command="Command")
    def addCommand(self, command):
        from ab.javax.microedition.lcdui.Command import Command
        self.commandStack.push(command)
        java_super_call(super(CommandForm, self), "addCommand", command)
    

    def removeAllCommands(self):
        from ab.javax.microedition.lcdui.Command import Command
        size = self.commandStack.size()
        for index in range(0, size):
            java_super_call(super(CommandForm, self), "removeCommand", self.commandStack.pop())
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.NullCommandListener import NullCommandListener
# from org.allbinary.canvas.Processor import Processor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABStack import ABStack
from ab.org.allbinary.graphics.displayable.screen.ScreenRepaintProcessorFactory import ScreenRepaintProcessorFactory


def _CommandForm_NULL_COMMAND_FORM():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(CommandForm, "NULL_COMMAND_FORM", _CommandForm_NULL_COMMAND_FORM)

