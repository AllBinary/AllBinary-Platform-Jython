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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameKeyUtil(object):
    instance = None
    

    def isDirectionKey(self, key):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        if key == Canvas.UP or key == Canvas.DOWN or key == Canvas.LEFT or key == Canvas.RIGHT:
            return True
        else:
            return False
    

    @staticmethod
    def getInstance():
        return GameKeyUtil.instance
# from javax.microedition.lcdui.Canvas import Canvas


def _GameKeyUtil_instance():
    return GameKeyUtil()

lazy_static(GameKeyUtil, "instance", _GameKeyUtil_instance)

