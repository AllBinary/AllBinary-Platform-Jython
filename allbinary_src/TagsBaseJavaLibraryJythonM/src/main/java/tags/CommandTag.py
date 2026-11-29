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
# package tags

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.tags.CustomTagSupport import CustomTagSupport


@java_inherited_overloads
class CommandTag(CustomTagSupport):
    def _java_defaults(self):
        vars(self).setdefault("tagStrings", None)
        vars(self).setdefault("command", None)

    def _init_fields(self):
        self.tagStrings = TagStrings.getInstance()
        if "command" not in vars(self): self.command = None
    

    def __init__(self):
        CommandTag._java_defaults(self)
        super(CommandTag, self).__init__()
        CommandTag._init_fields(self)
    

    def setCommand(self, command):
        self.command = command
    

    def getCommand(self):
        return self.command
from ab.tags.TagStrings import TagStrings


