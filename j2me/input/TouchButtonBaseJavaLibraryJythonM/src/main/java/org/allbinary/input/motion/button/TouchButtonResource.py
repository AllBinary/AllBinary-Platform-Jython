# -*- coding: utf-8 -*-
# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class TouchButtonResource(object):

    def _init_fields(self):
        if "RESOURCE" not in vars(self): self.RESOURCE = None
        if "HINT" not in vars(self): self.HINT = None
    

    @java_hints(resource="str", hint="str")
    def __init__(self, resource, hint):
        TouchButtonResource._init_fields(self)
        self.RESOURCE = resource
        self.HINT = hint


