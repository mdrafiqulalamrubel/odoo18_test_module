<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Tree View -->
    <record id="view_my_model_tree" model="ir.ui.view">
        <field name="name">my_module.my_model.tree</field>
        <field name="model">my_module.my_model</field>
        <field name="arch" type="xml">
            <tree>
                <field name="name"/>
                <field name="date"/>
            </tree>
        </field>
    </record>

    <!-- Form View -->
    <record id="view_my_model_form" model="ir.ui.view">
        <field name="name">my_module.my_model.form</field>
        <field name="model">my_module.my_model</field>
        <field name="arch" type="xml">
            <form>
                <sheet>
                    <group>
                        <field name="name"/>
                        <field name="description"/>
                        <field name="date"/>
                    </group>
                </sheet>
            </form>
        </field>
    </record>

    <!-- Action -->
    <record id="action_my_model" model="ir.actions.act_window">
        <field name="name">My Model</field>
        <field name="type">ir.actions.act_window</field>
        <field name="res_model">my_module.my_model</field>
        <field name="view_mode">tree,form</field>
    </record>

    <!-- Menu -->
    <menuitem id="menu_my_module_root"
              name="My Module"
              sequence="10"/>

    <menuitem id="menu_my_model"
              name="My Model"
              parent="menu_my_module_root"
              action="action_my_model"
              sequence="10"/>
</odoo>