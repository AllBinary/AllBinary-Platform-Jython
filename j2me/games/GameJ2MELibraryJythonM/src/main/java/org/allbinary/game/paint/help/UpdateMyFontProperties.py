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
# package org.allbinary.game.paint.help

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class UpdateMyFontProperties(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.actionStringArray = StringUtil.getInstance().getArrayInstance()
        self.keymappingBeginWidthArray = NullUtil.getInstance().NULL_INT_ARRAY
        self.actionStringDeltaXArray = NullUtil.getInstance().NULL_INT_ARRAY
        self.inputDeltaXArray = NullUtil.getInstance().NULL_INT_ARRAY_ARRAY
        self.sepArray = StringUtil.getInstance().ONE_EMPTY_STRING_ARRAY_OF_ARRAYS
        self.sepWidthArray = NullUtil.getInstance().NULL_INT_ARRAY_ARRAY
        if "charHeight" not in vars(self): self.charHeight = 0

    def __init__(self):
        UpdateMyFontProperties._init_fields(self)
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


