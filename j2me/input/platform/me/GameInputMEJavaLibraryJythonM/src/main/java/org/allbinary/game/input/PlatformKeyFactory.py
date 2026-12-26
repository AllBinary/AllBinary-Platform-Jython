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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PlatformKeyFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if PlatformKeyFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            PlatformKeyFactory.instance = PlatformKeyFactory()
        return PlatformKeyFactory.instance
    

    @java_hints(keyCode="int")
    def getString(self, keyCode):
        from ab.org.allbinary.game.input.J2MEGameKey import J2MEGameKey
        return J2MEGameKey.getString(keyCode)
    

    @java_hints(input="Input")
    def isSubmission(self, input):
        from ab.org.allbinary.game.input.J2MEKeyFactory import J2MEKeyFactory
        return J2MEKeyFactory.getInstance().isSubmission(input)
    

    @java_hints(input="Input")
    def isDelete(self, input):
        from ab.org.allbinary.game.input.J2MEKeyFactory import J2MEKeyFactory
        return J2MEKeyFactory.getInstance().isDelete(input)
    

    @java_hints(input="Input")
    def isBackSpace(self, input):
        from ab.org.allbinary.game.input.J2MEKeyFactory import J2MEKeyFactory
        return J2MEKeyFactory.getInstance().isBackSpace(input)
    

    @java_hints(input="Input")
    def isLeft(self, input):
        from ab.org.allbinary.game.input.J2MEKeyFactory import J2MEKeyFactory
        return J2MEKeyFactory.getInstance().isLeft(input)
    

    @java_hints(input="Input")
    def isRight(self, input):
        from ab.org.allbinary.game.input.J2MEKeyFactory import J2MEKeyFactory
        return J2MEKeyFactory.getInstance().isRight(input)
    

    @java_hints(input="Input")
    def isUp(self, input):
        from ab.org.allbinary.game.input.J2MEKeyFactory import J2MEKeyFactory
        return J2MEKeyFactory.getInstance().isUp(input)
    

    @java_hints(input="Input")
    def isDown(self, input):
        from ab.org.allbinary.game.input.J2MEKeyFactory import J2MEKeyFactory
        return J2MEKeyFactory.getInstance().isDown(input)
    

    @java_hints(input="Input")
    def isEnter(self, input):
        from ab.org.allbinary.game.input.J2MEKeyFactory import J2MEKeyFactory
        return J2MEKeyFactory.getInstance().isEnter(input)
# from org.allbinary.logic.NullUtil import NullUtil


def _PlatformKeyFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(PlatformKeyFactory, "instance", _PlatformKeyFactory_instance)

