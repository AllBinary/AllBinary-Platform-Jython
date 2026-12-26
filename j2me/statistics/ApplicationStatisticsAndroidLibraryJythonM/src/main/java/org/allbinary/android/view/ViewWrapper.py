# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.android.view

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.android.view.BaseViewWrapper import BaseViewWrapper


@java_inherited_overloads
class ViewWrapper(BaseViewWrapper):
    def _java_defaults(self):
        vars(self).setdefault("view", None)

    def _init_fields(self):
        if "view" not in vars(self): self.view = None
    

    @java_hints(view="View")
    def __init__(self, view):
        ViewWrapper._java_defaults(self)
        from ab.android.view.View import View
        super(ViewWrapper, self).__init__()
        ViewWrapper._init_fields(self)
        self.view = view
    

    def invalidate(self):
        self.view.invalidate()
    

    def postInvalidate(self):
        self.view.postInvalidate()
# from android.view.View import View


