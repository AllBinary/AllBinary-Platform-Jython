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
# package org.allbinary.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate


class CustomGameMenuUtil(object):
    

    @staticmethod
    def add(canvas):
        from ab.org.allbinary.AppletUtil import AppletUtil
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        gameCommandsFactory = GameCommandsFactory.getInstance()
        if AppletUtil.isAppletLoader(canvas):
            pass
        elif java_predicate(J2MEUtil, "isHTML"):
            pass
        else:
            canvas.addCommand(gameCommandsFactory.EXIT_COMMAND)
# from org.allbinary.AppletUtil import AppletUtil
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas


