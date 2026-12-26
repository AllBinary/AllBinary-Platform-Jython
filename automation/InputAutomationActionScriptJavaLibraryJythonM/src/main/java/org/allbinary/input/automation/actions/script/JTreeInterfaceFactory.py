# -*- coding: utf-8 -*-
# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.input.automation.actions.script

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class JTreeInterfaceFactory(object):
    instance = None

    def _init_fields(self):
        if "jTreeInterface" not in vars(self): self.jTreeInterface = None

    def __init__(self):
        JTreeInterfaceFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return JTreeInterfaceFactory.instance
    

    @java_hints(jTreeInterface="JTreeInterface")
    def set(self, jTreeInterface):
        self.jTreeInterface = jTreeInterface
    

    def getJTreeInterface(self):
        return self.jTreeInterface


def _JTreeInterfaceFactory_instance():
    return JTreeInterfaceFactory()

lazy_static(JTreeInterfaceFactory, "instance", _JTreeInterfaceFactory_instance)

