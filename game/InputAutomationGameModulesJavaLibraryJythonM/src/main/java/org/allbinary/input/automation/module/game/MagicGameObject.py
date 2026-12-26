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
# package org.allbinary.input.automation.module.game

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.module.game.MeteredGameObject import MeteredGameObject
from ab.org.allbinary.input.automation.module.game.MagicGameObjectInterface import MagicGameObjectInterface


@java_inherited_overloads
class MagicGameObject(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(MeteredGameObject, MagicGameObjectInterface))
    def _java_defaults(self):
        vars(self).setdefault("MP_LABEL", None)

    def _init_fields(self):
        self.MP_LABEL = "MP:"
    

    @java_hints(bufferedImage="list[BufferedImage]", minX="int", maxX="int", y="int")
    def __init__(self, bufferedImage, minX, maxX, y):
        MagicGameObject._java_defaults(self)
        super(MagicGameObject, self).__init__(bufferedImage, minX, maxX, y)
        MagicGameObject._init_fields(self)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        stringBuffer.append(self.MP_LABEL)
        stringBuffer.append(java_super_call(super(MagicGameObject, self), "toString"))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


