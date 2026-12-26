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
# package org.allbinary.graphics.displayable.command

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MyCommandsFactory(object):
    instance = None

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Command import Command
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.NO_COMMAND = Command(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING, -1, -1)
        self.GAUGE_CHANGE = Command("GAUGE_CHANGE", StringUtil.getInstance().EMPTY_STRING, Command.ITEM, 1)
        self.SET_DISPLAYABLE = Command("Display", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 2)
        self.PAUSE_COMMAND = Command("Pause", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 0)
        self.RESUME_COMMAND = Command("Resume", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 0)
    

    @staticmethod
    def getInstance():
        return MyCommandsFactory.instance
    

    def __init__(self):
        MyCommandsFactory._init_fields(self)
# from javax.microedition.lcdui.Command import Command
# from org.allbinary.logic.string.StringUtil import StringUtil


def _MyCommandsFactory_instance():
    return MyCommandsFactory()

lazy_static(MyCommandsFactory, "instance", _MyCommandsFactory_instance)

