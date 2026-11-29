# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2022 AllBinary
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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AboutCommandProcessor(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return AboutCommandProcessor.instance
    

    def process(self, midletCommandListener, command, canvas):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.javax.microedition.lcdui.Command import Command
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        midletCommandListener.commandAction(command, canvas)
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener


def _AboutCommandProcessor_instance():
    return AboutCommandProcessor()

lazy_static(AboutCommandProcessor, "instance", _AboutCommandProcessor_instance)

