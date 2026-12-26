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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.form.item.ABTextItem import ABTextItem


@java_inherited_overloads
class CommandTextItem(ABTextItem):
    def _java_defaults(self):
        vars(self).setdefault("command", None)

    def _init_fields(self):
        if "command" not in vars(self): self.command = None
    

    @java_hints(command="Command", layout="int", altText="str", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, command, layout, altText, backgroundBasicColor, foregroundBasicColor):
        CommandTextItem._java_defaults(self)
        from ab.javax.microedition.lcdui.Command import Command
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(CommandTextItem, self).__init__(command.getLabel(), layout, altText, backgroundBasicColor, foregroundBasicColor)
        CommandTextItem._init_fields(self)
        self.command = command
    

    def isFocusable(self):
        return True
    

    def getCommand(self):
        from ab.javax.microedition.lcdui.Command import Command
        return self.command
# from javax.microedition.lcdui.Command import Command
# from org.allbinary.graphics.color.BasicColor import BasicColor


