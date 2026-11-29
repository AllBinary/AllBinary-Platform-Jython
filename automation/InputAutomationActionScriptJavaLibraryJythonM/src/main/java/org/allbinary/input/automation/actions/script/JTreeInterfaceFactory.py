# -*- coding: utf-8 -*-
# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.input.automation.actions.script

from __future__ import absolute_import, division, print_function, unicode_literals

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
    

    def set(self, jTreeInterface):
        self.jTreeInterface = jTreeInterface
    

    def getJTreeInterface(self):
        return self.jTreeInterface


def _JTreeInterfaceFactory_instance():
    return JTreeInterfaceFactory()

lazy_static(JTreeInterfaceFactory, "instance", _JTreeInterfaceFactory_instance)

