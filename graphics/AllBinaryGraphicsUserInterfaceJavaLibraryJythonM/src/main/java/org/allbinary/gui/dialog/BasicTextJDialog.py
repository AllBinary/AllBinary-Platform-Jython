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
# package org.allbinary.gui.dialog

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from javax.swing.JDialog import JDialog


@java_inherited_overloads
class BasicTextJDialog(JDialog):
    def _java_defaults(self):
        vars(self).setdefault("closeListenerInterface", None)
        vars(self).setdefault("jButton1", None)
        vars(self).setdefault("textJLabel", None)

    def _init_fields(self):
        if "closeListenerInterface" not in vars(self): self.closeListenerInterface = None
        if "jButton1" not in vars(self): self.jButton1 = None
        if "textJLabel" not in vars(self): self.textJLabel = None

    def __init__(self, *args):
        if len(args) == 3:
            BasicTextJDialog._constructor3(self, *args)
        elif len(args) == 1:
            BasicTextJDialog._constructor1(self, *args)
    

    @java_hints(parent="Frame", modal="bool", text="str")
    def _constructor3(self, parent, modal, text):
        BasicTextJDialog._java_defaults(self)
        super(BasicTextJDialog, self).__init__(parent, modal)
        BasicTextJDialog._init_fields(self)
        self.initComponents()
        self.setText(text)
    

    @java_hints(text="str")
    def setText(self, text):
        self.textJLabel.setText(text)
    

    @java_hints(closeListenerInterface="CloseJDialogListenerInterface")
    def addCloseListener(self, closeListenerInterface):
        self.closeListenerInterface = closeListenerInterface
    

    @java_hints(text="str")
    def _constructor1(self, text):
        BasicTextJDialog._java_defaults(self)
        super(BasicTextJDialog, self).__init__()
        BasicTextJDialog._init_fields(self)
        self.initComponents()
        self.textJLabel.setText(text)
    

    def initComponents(self):
        self.jButton1 = JButton()
        self.textJLabel = JLabel()
        self.setDefaultCloseOperation(WindowConstants.DISPOSE_ON_CLOSE)
        self.jButton1.setText("OK")
        _java_listener_owner = self
        class _JavaListenerN66400(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "jButton1ActionPerformed") else _java_listener_owner).jButton1ActionPerformed(evt)
        self.jButton1.addActionListener(_JavaListenerN66400()
            )
        self.textJLabel.setText("No Text Set")
        layout = GroupLayout(self.getContentPane())
        self.getContentPane().setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addGap(80, 80, 80).addComponent(self.jButton1)).addGroup(layout.createSequentialGroup().addContainerGap().addComponent(self.textJLabel, GroupLayout.DEFAULT_SIZE, 184, 32767))).addContainerGap()))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addGap(20, 20, 20).addComponent(self.textJLabel, GroupLayout.PREFERRED_SIZE, 20, GroupLayout.PREFERRED_SIZE).addGap(30, 30, 30).addComponent(self.jButton1)))
        self.pack()
    

    @java_hints(evt="ActionEvent")
    def jButton1ActionPerformed(self, evt):
        self.setVisible(False)
        if self.closeListenerInterface is not None:
            self.closeListenerInterface.onClose()
    

    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.org.allbinary.thread.ARunnable import ARunnable
        class _JavaListenerN67327(ARunnable):
            
            

            def run(self):
                BasicTextJDialog(JFrame(), True, "Test").setVisible(True)
        EventQueue.invokeLater(_JavaListenerN67327()
            )
# from org.allbinary.thread.ARunnable import ARunnable
# from java.awt.EventQueue import EventQueue
# from java.awt.Frame import Frame
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from javax.swing.GroupLayout import GroupLayout
# from javax.swing.JButton import JButton
# from javax.swing.JFrame import JFrame
# from javax.swing.JLabel import JLabel
# from javax.swing.WindowConstants import WindowConstants


